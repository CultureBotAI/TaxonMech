(() => {
  "use strict";
  const load = window.TaxonMechData.loadJSON;
  const perPage = 50;
  let manifest;
  let lastChunk;
  document.querySelector(".mt-skip").addEventListener("click", event => {
    event.preventDefault();
    document.getElementById("main").focus();
  });
  MechTree.mount(document.getElementById("taxon-tree"), {
    title: "Taxa", groupsPartitionRecords: true,
    relationshipsNote: "Open the taxon record for its published lineage and annotations.",
    async groups() {
      manifest = await load("tree/groups.json");
      return manifest.groups;
    },
    async records(domain, rank, requested) {
      const group = manifest.groups.find(item => item.id === domain);
      const category = group.children.find(item => item.id === rank);
      const pages = Math.ceil(category.count / perPage);
      const page = Math.max(1, Math.min(requested, pages));
      const offset = (page - 1) * perPage;
      const path = "tree/" + category.prefix + "-" + Math.floor(offset / manifest.chunkSize) + ".json.gz";
      if (!lastChunk || lastChunk.path !== path) lastChunk = {path, rows: await load(path)};
      const start = offset % manifest.chunkSize;
      const items = lastChunk.rows.slice(start, start + perPage).map(([id, label]) => ({id, label}));
      return {page, pages, total: category.count, items};
    },
    async record(id) {
      const match = /^NCBITaxon:([1-9][0-9]*)$/.exec(id);
      if (!match || !Number.isSafeInteger(Number(match[1]))) return null;
      const bucket = String(Math.floor(Number(match[1]) / 1000)).padStart(4, "0");
      let rows;
      try { rows = await load("taxon-details/" + bucket + ".json.gz"); }
      catch (err) { if (err.status === 404) return null; throw err; }
      return rows[id] ? {id, label: rows[id].label, url: "taxon.html?id=" + encodeURIComponent(id), relations: []} : null;
    },
  });
})();
