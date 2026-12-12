/* Verify the 2026-12-12 catalogue facet PR in real Chrome. Inputs: a candidate
 * Pages tree and its published baseline for unchanged detail shards. Reports
 * actual browser timings, filter coverage, detail navigation and mobile layout. */
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const {gunzipSync, gzipSync} = require("node:zlib");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright");
const [candidate, baseline] = process.argv.slice(2).map(value => path.resolve(value));
const types = {".html": "text/html", ".js": "application/javascript", ".css": "text/css",
               ".json": "application/json", ".gz": "application/gzip"};
const server = http.createServer((req, response) => {
  const name = new URL(req.url, "http://localhost").pathname.slice(1);
  for (const dir of [candidate, baseline]) {
    const file = path.resolve(dir, name);
    if (file.startsWith(dir + path.sep) && fs.existsSync(file) && fs.statSync(file).isFile()) {
      response.writeHead(200, {"Content-Type": types[path.extname(file)] || "application/octet-stream"});
      fs.createReadStream(file).pipe(response);
      return;
    }
  }
  response.writeHead(404).end();
});

async function run() {
  const rows = JSON.parse(gunzipSync(fs.readFileSync(path.join(candidate, "index.json.gz"))));
  const last = rows.at(-1);
  const baselineIndex = path.join(baseline, "index.json.gz");
  assert.ok(last && last.content && fs.existsSync(baselineIndex));
  await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
  const base = process.env.TAXONMECH_SITE_URL || ("http://127.0.0.1:" + server.address().port + "/");
  const browser = await chromium.launch({executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE || undefined});
  try {
    const page = await browser.newPage({viewport: {width: 1280, height: 850}});
    const errors = [];
    page.on("pageerror", error => errors.push(String(error)));
    const ready = () => page.locator("#taxon-content-controls").waitFor({state: "visible", timeout: 120000});
    const firstLoad = Date.now();
    await page.goto(base + "browse.html");
    await ready();
    console.log("Catalogue and controls ready after", Date.now() - firstLoad, "ms");
    const strip = page.locator("#taxon-results .mech-content-strip");
    assert.equal(await strip.count(), Math.min(rows.length, 200));
    assert.equal(await page.locator('[data-content-filter="synonyms"] option[value="present"]').innerText(),
                 "Recorded (" + rows.filter(row => row.content[0] === "+").length + ")");
    const states = {"+": "present", "-": "missing", "?": "unassessed", "/": "inapplicable"};
    const marker = rows.find(row => row.content[0] === "+" && row.content[2] === "-") || last;
    const keys = ["synonyms", "strains", "mappings"];
    for (const i of [0, 2]) await page.locator('[data-content-filter="' + keys[i] + '"]').selectOption(states[marker.content[i]]);
    const expected = rows.filter(row => row.content[0] === marker.content[0] && row.content[2] === marker.content[2]);
    assert.match(await page.locator("#taxon-status").innerText(), new RegExp("^" + expected.length + " of " + rows.length));
    assert.equal(await strip.count(), Math.min(200, expected.length));
    for (let i = 0; i < Math.min(3, expected.length); i++) {
      assert.deepEqual(await strip.nth(i).locator(":scope > span").evaluateAll(cells => cells.map(c => c.dataset.state)),
                       Array.from(expected[i].content, code => states[code]));
    }
    const bookmark = page.url();
    const rank = marker.rank || "NO_RANK";
    await page.locator("#taxon-rank-filter").selectOption(rank);
    const ranked = expected.filter(row => (row.rank || "NO_RANK") === rank);
    const mixedBookmark = new URL(page.url());
    assert.equal(mixedBookmark.searchParams.get("rank"), rank);
    mixedBookmark.searchParams.set("campaign", "review");
    await page.goto(mixedBookmark.href);
    await ready();
    assert.equal(await page.locator("#taxon-rank-filter").inputValue(), rank);
    assert.match(await page.locator("#taxon-status").innerText(), new RegExp("^" + ranked.length + " of "));
    assert.equal(new URL(page.url()).searchParams.get("campaign"), "review");
    await page.locator("#taxon-reset").click();
    assert.equal(new URL(page.url()).search, "?campaign=review");
    await page.goto(bookmark);
    await ready();
    await page.locator("#taxon-results tbody a").first().click();
    await page.getByRole("heading", {name: expected[0].label, exact: true}).waitFor();
    await page.goBack();
    await ready();
    assert.equal(page.url(), bookmark);
    assert.match(await page.locator("#taxon-status").innerText(), new RegExp("^" + expected.length + " of "));
    await page.locator("#taxon-reset").focus();
    await page.keyboard.press("Enter");
    assert.equal(new URL(page.url()).search, "");
    await page.locator("#taxon-query").fill(last.identifier);
    await page.waitForFunction(id => Array.from(document.querySelectorAll("#taxon-results tbody tr")).some(
      tr => tr.cells[1].textContent === id), last.identifier);
    const deep = page.locator("#taxon-results tbody tr").filter({has: page.getByText(last.identifier, {exact: true})});
    assert.deepEqual(await deep.locator(".mech-content-strip > span").evaluateAll(cells => cells.map(c => c.dataset.state)),
                     Array.from(last.content, code => states[code]));
    await page.setViewportSize({width: 390, height: 844});
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "mobile page overflows horizontally");
    await page.goto(base + "browse.html?content-synonyms=unassessed");
    await ready();
    assert.equal(await page.locator('[data-content-filter="synonyms"]').inputValue(), "unassessed");
    assert.equal(await strip.count(), rows.filter(row => row.content[0] === "?").length);
    assert.match(page.url(), /content-synonyms=unassessed/);
    await page.goto(base + "browse.html?content-synonyms=recorded&campaign=review");
    await ready();
    assert.equal(await page.locator('[data-content-filter="synonyms"]').evaluate(
      control => control.selectedOptions[0]?.textContent), "Any");
    assert.equal(new URL(page.url()).search, "?campaign=review");
    const offline = await browser.newPage({javaScriptEnabled: false, viewport: {width: 390, height: 844}});
    const noJsName = rows.length > 200 ? "browse-2.html" : "browse.html";
    await offline.goto(base + noJsName);
    const strips = offline.locator("#taxon-results .mech-content-strip");
    assert.equal(await strips.count(), Math.min(200, rows.length > 200 ? rows.length - 200 : rows.length));
    assert.equal(await offline.locator("#taxon-content-controls").isVisible(), false);
    assert.ok((await strips.first().getAttribute("aria-labelledby")).startsWith("rc"));
    assert.ok((await strips.first().ariaSnapshot()).includes("Synonym listing:"));
    for (const failure of ["helper", "profile", "control", "vector"]) {
      const broken = await browser.newPage();
      broken.on("pageerror", error => errors.push(String(error)));
      const sample = [{...last}];
      if (failure === "vector") sample[0].content = "invalid";
      await broken.route("**/index.json.gz", route => route.fulfill({
        contentType: "application/gzip", body: gzipSync(JSON.stringify(sample)),
      }));
      if (failure === "helper") await broken.route("**/record-facets.js", route => route.abort());
      if (failure === "profile" || failure === "control") {
        await broken.route("**/browse.html*", async route => {
          const response = await route.fetch();
          const pageHTML = await response.text();
          const html = failure === "profile"
            ? pageHTML.replace(/(id="record-content-profile">)[^<]+/, "$1{")
            : pageHTML.replace('data-content-filter="synonyms"', 'data-content-filter="unknown"');
          assert.notEqual(html, pageHTML);
          await route.fulfill({response, body: html});
        });
      }
      await broken.goto(base + "browse.html?q=" + encodeURIComponent(last.identifier));
      await broken.locator("#taxon-search").waitFor({state: "visible"});
      assert.match(await broken.locator("#taxon-status").innerText(), /^1 of 1 records match/);
      assert.equal(await broken.locator("#taxon-results tbody a").count(), 1);
      await broken.goto(base + "browse.html?content-synonyms=unassessed&campaign=test");
      await broken.getByRole("link", {name: "Clear record-content filters"}).waitFor();
      assert.equal(await broken.locator("#taxon-results tbody tr").count(), 0);
      assert.match(broken.url(), /content-synonyms=unassessed/);
      await broken.locator("#taxon-reset").click();
      assert.equal(new URL(broken.url()).search, "?campaign=test");
      assert.match(await broken.locator("#taxon-status").innerText(), /^1 of 1 records match/);
      await broken.close();
    }
    assert.deepEqual(errors, []);
    console.log("Verified full catalogue", rows.length, "records; combined query", expected.length,
                "matches; final index record", last.identifier, "; accessible static strips on", noJsName);
  } finally {
    await browser.close();
  }
}
run().catch(error => { console.error(error); process.exitCode = 1; }).finally(() => server.close());
