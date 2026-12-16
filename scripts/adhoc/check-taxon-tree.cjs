// Verify the Taxon tree and its native record links (2026-12-15).
// Input: served Pages directory URL. Output: checked category, record and navigation status.
const assert = require("node:assert/strict");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright");

async function main() {
  const base = new URL(process.argv[2]);
  if (!base.pathname.endsWith("/")) base.pathname += "/";
  const browser = await chromium.launch({channel: "chrome"});
  const page = await browser.newPage({viewport: {width: 320, height: 900}});
  const errors = [], requests = [];
  page.on("pageerror", error => errors.push(error.message));
  page.on("request", request => requests.push(request.url()));
  try {
    await page.goto(new URL("index.html", base).href);
    await page.getByRole("link", {name: "Explore the taxon tree"}).click();
    const treeURL = new URL("taxon-tree.html", base);
    await page.waitForURL(treeURL.href);
    const category = page.locator(".mt-chart-link").first();
    await category.waitFor();
    assert.equal(requests.filter(url => url.includes("/tree/chunk-")).length, 0);
    assert.equal(requests.filter(url => url.includes("taxon-details/")).length, 0);
    const numbers = await (await page.request.get(new URL("tree/groups.json", base).href)).json();
    assert.equal(await page.locator(".mt-branch").count(), numbers.groups.length);
    assert.ok(numbers.groups.every(group => group.count === group.children.reduce((n, child) => n + child.count, 0)));

    await category.focus();
    await page.keyboard.press("Enter");
    const first = page.locator(".mt-record").first();
    await first.waitFor();
    const categoryURL = page.url();
    const id = await first.locator(".mt-id").textContent();
    await first.click();
    const full = page.getByRole("link", {name: "Open full record"});
    await full.waitFor();
    const destination = new URL(await full.getAttribute("href"), page.url()).href;
    assert.equal(destination, new URL("taxon.html?id=" + encodeURIComponent(id), base).href);
    const deepLink = page.url();
    await full.click();
    await page.waitForURL(destination);
    await page.locator("#taxon-record h1").waitFor();
    assert.ok((await page.locator("#taxon-record").textContent()).includes(id));
    await page.goBack();
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), id);
    await page.goBack();
    await first.waitFor();
    assert.equal(page.url(), categoryURL);
    await page.goto("about:blank");
    await page.goto(deepLink);
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), id);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    assert.ok(requests.some(url => url.includes("/tree/chunk-")));
    assert.equal(requests.filter(url => url.includes("index.json.gz")).length, 0);

    assert.deepEqual(errors, []);
    console.log("Verified Taxon tree, " + id + ", native record, history and direct link.");
  } finally { await browser.close(); }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
