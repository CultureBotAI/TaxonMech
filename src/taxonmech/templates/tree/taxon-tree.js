(() => {
  "use strict";
  const load = window.TaxonMechData.loadJSON;
  const perPage = 50;
  let manifestRequest;
  function manifest() {
    if (!manifestRequest) manifestRequest = load("tree/groups.json").catch(error => {
      manifestRequest = null;
      throw error;
    });
    return manifestRequest;
  }
  let lastPath, lastRows;
  function chunk(path) {
    if (lastPath !== path) {
      lastPath = path;
      lastRows = load("tree/" + path).catch(error => {
        if (lastPath === path) lastPath = null;
        throw error;
      });
    }
    return lastRows;
  }
  document.querySelector(".mt-skip").addEventListener("click", event => {
    event.preventDefault();
    document.getElementById("main").focus();
  });
  MechTree.mount(document.getElementById("taxon-tree"), {
    title: "Taxa", groupsPartitionRecords: true,
    relationshipsNote: "Open the taxon record for its published lineage and annotations.",
    async groups() {
      return (await manifest()).groups;
    },
    async records(domain, rank, requested) {
      const {groups, chunkSize} = await manifest();
      const group = groups.find(item => item.id === domain);
      const category = group?.children.find(item => item.id === rank);
      if (!category?.count) return {page: 1, pages: 1, total: 0, items: []};
      const pages = Math.ceil(category.count / perPage);
      const number = Number(requested);
      const page = Math.max(1, Math.min(Number.isFinite(number) ? Math.trunc(number) : 1, pages));
      const offset = (page - 1) * perPage;
      const stop = Math.min(offset + perPage, category.count);
      const first = Math.floor(offset / chunkSize);
      const last = Math.ceil(stop / chunkSize);
      const chunks = await Promise.all(category.chunks.slice(first, last).map(chunk));
      const start = offset % chunkSize;
      const items = chunks.flat().slice(start, start + stop - offset).map(([id, label]) => ({id, label}));
      return {page, pages, total: category.count, items};
    },
    async record(id) {
      const match = /^NCBITaxon:([1-9][0-9]*)$/.exec(id);
      if (!match || !Number.isSafeInteger(Number(match[1]))) return null;
      const bucket = String(Math.floor(Number(match[1]) / 1000)).padStart(4, "0");
      let rows;
      try { rows = await load("taxon-details/" + bucket + ".json.gz"); }
      catch (err) { if (err?.status === 404) return null; throw err; }
      return rows[id] ? {id, label: rows[id].label || id, url: "taxon.html?id=" + encodeURIComponent(id), relations: []} : null;
    },
  });
})();
