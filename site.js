// Reads content from the published Google Sheet (config.js) or, as a fallback, content.csv.
(function () {
  function parseCSV(t) {
    t = t.replace(/^﻿/, ""); const rows = []; let row = [], f = "", q = false;
    for (let i = 0; i < t.length; i++) {
      const c = t[i];
      if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true;
      else if (c === ",") { row.push(f); f = ""; }
      else if (c === "\n" || c === "\r") { if (c === "\r" && t[i + 1] === "\n") i++; row.push(f); rows.push(row); row = []; f = ""; }
      else f += c;
    }
    if (f !== "" || row.length) { row.push(f); rows.push(row); }
    const head = (rows.shift() || []).map(h => h.trim().toLowerCase());
    if (!head.includes("page") || !head.includes("text")) throw new Error("not a content table");
    return rows.map(r => Object.fromEntries(head.map((h, i) => [h, (r[i] || "").trim()]))).filter(o => Object.values(o).some(Boolean));
  }
  async function get(u) { const r = await fetch(u, { cache: "no-cache" }); if (!r.ok) throw new Error(r.status); return r.text(); }
  async function load() {
    if (window.SHEET_CSV_URL) { try { return parseCSV(await get(window.SHEET_CSV_URL)); } catch (e) { console.warn("Sheet unavailable, using content.csv", e); } }
    return parseCSV(await get("content.csv"));
  }
  const safe = u => u && !/^\s*(javascript|data):/i.test(u) ? u : "";
  function el(tag, cls, text) { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function rich(parent, text) { // *italic* and [bracketed placeholders]
    if (text.startsWith("[")) parent.classList.add("todo");
    text.split("*").forEach((s, i) => { if (!s) return; if (i % 2) { const e = el("em"); e.textContent = s; parent.append(e); } else parent.append(s); });
  }
  function link(label, url) { const a = el("a", "", label); a.href = safe(url) || "#"; return a; }
  function item(r) {
    const li = el("li"); if (r.date) li.append(el("span", "date", r.date));
    if (r.text) { const s = el("span"); rich(s, r.text); li.append(s); }
    if (r.url) { if (r.text) li.append(" "); li.append(link(r.link_text || "link", r.url)); }
    return li;
  }
  function lists(root, rows) {
    const groups = new Map(); rows.forEach(r => { const k = r.section || ""; if (!groups.has(k)) groups.set(k, []); groups.get(k).push(r); });
    groups.forEach((rs, k) => { if (k) root.append(el("h2", "", k)); const ul = el("ul"); rs.forEach(r => ul.append(item(r))); root.append(ul); });
  }
  load().then(all => {
    const S = {}; all.filter(r => r.page === "settings").forEach(r => S[r.section] = r.text);
    const root = document.getElementById("content"), page = root.dataset.page; root.textContent = "";
    if (page === "home") {
      const top = el("div", "top"), left = el("div");
      (S.bio || "").split(/\n\s*\n/).filter(Boolean).forEach(p => { const e = el("p"); rich(e, p.trim()); left.append(e); });
      if (S.advisor) { const p = el("p"); p.append("I am advised by "); const a = link(S.advisor, S.advisor_url); p.append(a, "."); left.append(p); }
      const links = [["CV", S.cv_url], ["arXiv", S.arxiv_url], ["Google Scholar", S.scholar_url], ["GitHub", S.github_url]].filter(x => x[1]);
      if (links.length) { const p = el("p"); links.forEach((x, i) => { if (i) p.append(" · "); p.append(link(x[0], x[1])); }); left.append(p); }
      top.append(left);
      if (S.photo !== "none") { const ph = el("div", "photo"); if (S.photo) { const im = el("img"); im.src = safe(S.photo); im.alt = ""; ph.append(im); } else ph.textContent = "photo"; top.append(ph); }
      root.append(top);
      const news = all.filter(r => r.page === "news"); if (news.length) { root.append(el("h2", "", "News")); lists(root, news.map(r => ({ ...r, section: "" }))); }
    } else lists(root, all.filter(r => r.page === page));
    const foot = document.getElementById("foot"); foot.textContent = "";
    foot.append("Andrew Pendleton" + (S.affiliation ? " · " + S.affiliation : ""));
    if (S.email) { foot.append(" · "); if (/@/.test(S.email) && !S.email.startsWith("[")) foot.append(link(S.email, "mailto:" + S.email)); else { const s = el("span", "todo"); s.textContent = S.email; foot.append(s); } }
  }).catch(e => { document.getElementById("content").textContent = "Content could not be loaded."; console.error(e); });
})();
