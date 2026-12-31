// 3D Game Asset Library — gallery app
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

let CATALOG = null;
let activeCat = "all";
let query = "";

const glbUrl = (cat, m) => `${CATALOG.cdn}/${cat}/models/${m.file || (m.name + ".glb")}`;
// reference image extension can vary per model (.png for low-poly packs, .jpg for HQ PBR screenshots)
const refUrl = (cat, m) => `${CATALOG.cdn}/${cat}/references/${m.name}${m.ref_ext || ".png"}`;
const srcUrl = (cat, m) => `https://github.com/${CATALOG.repo}/blob/${CATALOG.sha}/assets/${cat}/models/${m.file || (m.name + ".glb")}`;
// VRM avatars (different format + filename; rendered by three-vrm, not <model-viewer>)
const vrmUrl = (cat, m) => `${CATALOG.cdn}/${cat}/models/${m.file}`;
const vrmSrcUrl = (cat, m) => `https://github.com/${CATALOG.repo}/blob/${CATALOG.sha}/assets/${cat}/models/${m.file}`;

// catalog.json lives in the GitHub repo; load it locally when present, else from jsDelivr CDN.
const CATALOG_SOURCES = [
  "catalog.json",
  "https://cdn.jsdelivr.net/gh/NissanL7/Model@41c05b6d7130d8cbc9478b1324f8347b8de51897/web/catalog.json",
];

async function boot() {
  CATALOG = null;
  for (const url of CATALOG_SOURCES) {
    try {
      const r = await fetch(url, { cache: "no-store" });
      if (r.ok) { CATALOG = await r.json(); break; }
    } catch (e) { /* try next */ }
  }
  if (!CATALOG) {
    $("#grid").innerHTML = `<div class="empty">Failed to load catalog.json</div>`;
    return;
  }
  $("#subtitle").textContent = `${CATALOG.total} free CC0/MIT models — preview in 3D & download`;
  $("#repo-link").href = `https://github.com/${CATALOG.repo}`;
  buildSidebar();
  render();
  $("#search").addEventListener("input", (e) => { query = e.target.value.trim().toLowerCase(); render(); });
  bindModal();
}

function buildSidebar() {
  const sb = $("#sidebar");
  const all = document.createElement("button");
  all.innerHTML = `<span>All models</span><span class="cnt">${CATALOG.total}</span>`;
  all.dataset.cat = "all";
  sb.appendChild(all);
  for (const c of CATALOG.categories) {
    const b = document.createElement("button");
    b.dataset.cat = c.id;
    b.innerHTML = `<span>${c.title}</span><span class="cnt">${c.count}</span>`;
    sb.appendChild(b);
  }
  sb.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    activeCat = b.dataset.cat;
    query = ""; $("#search").value = "";
    render();
  });
}

function matches(m) {
  if (!query) return true;
  return m.name.toLowerCase().includes(query) || (m.desc || "").toLowerCase().includes(query);
}

function render() {
  $$("#sidebar button").forEach((b) => b.classList.toggle("active", b.dataset.cat === activeCat));
  const grid = $("#grid");
  grid.innerHTML = "";
  let shown = 0;
  let title = "All models", blurb = "", count = CATALOG.total;

  const cats = activeCat === "all" ? CATALOG.categories : CATALOG.categories.filter((c) => c.id === activeCat);
  if (activeCat !== "all" && cats[0]) { title = cats[0].title; blurb = cats[0].blurb; count = cats[0].count; }
  if (query) { title = `Search: “${query}”`; blurb = ""; count = 0; }

  for (const c of cats) {
    for (const m of c.models) {
      if (!matches(m)) continue;
      count += query ? 1 : 0;
      shown++;
      grid.appendChild(card(c.id, m, c.type));
    }
  }
  $("#cat-title").textContent = title;
  $("#cat-blurb").textContent = blurb;
  $("#cat-count").textContent = `${query ? shown : count} model${(query ? shown : count) === 1 ? "" : "s"}`;
  $("#empty").hidden = shown > 0;
}

function card(cat, m, type) {
  const el = document.createElement("div");
  el.className = "card";
  if (type === "vrm") {
    el.innerHTML = `
      <div class="thumb vrm-thumb"><span>VRM</span></div>
      <div class="meta">
        <div class="name">${m.name}</div>
        <div class="desc">${m.desc || ""}</div>
        <div class="row">
          <button class="btn primary view">View 3D</button>
          <a class="btn" href="${vrmUrl(cat, m)}" download>⬇ .vrm</a>
        </div>
      </div>`;
    el.querySelector(".view").addEventListener("click", () => openVRMModal(cat, m));
    el.querySelector(".vrm-thumb").addEventListener("click", () => openVRMModal(cat, m));
    return el;
  }
  el.innerHTML = `
    <img class="thumb" loading="lazy" alt="${m.name}" src="${refUrl(cat, m)}"
         onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'thumbph',textContent:'◈'}))">
    <div class="meta">
      <div class="name">${m.name}</div>
      <div class="desc">${m.desc || ""}</div>
      <div class="row">
        <button class="btn primary view">View 3D</button>
        <a class="btn" href="${glbUrl(cat, m)}" download>⬇ .glb</a>
      </div>
    </div>`;
  el.querySelector(".view").addEventListener("click", () => openModal(cat, m));
  el.querySelector(".thumb").addEventListener("click", () => openModal(cat, m));
  return el;
}

function bindModal() {
  $$("[data-close]").forEach((el) => el.addEventListener("click", closeModal));
  $$("[data-vrm-close]").forEach((el) => el.addEventListener("click", closeVRMModal));
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (!$("#vrm-modal").hidden) closeVRMModal();
    else closeModal();
  });
}

function openModal(cat, m) {
  const v = $("#viewer");
  v.setAttribute("src", glbUrl(cat, m));
  $("#d-name").textContent = m.name;
  $("#d-desc").textContent = m.desc || "";
  const c = CATALOG.categories.find((x) => x.id === cat);
  $("#d-cat").textContent = c ? c.title : cat;
  $("#d-meta").innerHTML =
    `<span class="pill">License: ${c ? c.license : "—"}</span>` +
    `<span class="pill">${cat}</span>`;
  $("#d-download").href = glbUrl(cat, m);
  $("#d-source").href = srcUrl(cat, m);
  $("#modal").hidden = false;
  document.body.style.overflow = "hidden";
}

function closeModal() {
  $("#modal").hidden = true;
  $("#viewer").removeAttribute("src"); // free GPU resources
  document.body.style.overflow = "";
}

// ---- VRM viewer (three-vrm, loaded on demand) ----
let vrmViewer = null;

async function openVRMModal(cat, m) {
  $("#vrm-name").textContent = m.name;
  $("#vrm-desc").textContent = m.desc || "";
  const c = CATALOG.categories.find((x) => x.id === cat);
  $("#vrm-cat").textContent = c ? c.title : cat;
  $("#vrm-download").href = vrmUrl(cat, m);
  $("#vrm-source").href = vrmSrcUrl(cat, m);
  $("#vrm-modal").hidden = false;
  document.body.style.overflow = "hidden";
  const loading = $("#vrm-loading");
  loading.hidden = false;
  loading.textContent = "Loading VRM…";
  try {
    if (!vrmViewer) vrmViewer = await import("./vrm-viewer.js");
    await vrmViewer.loadVRM(vrmUrl(cat, m));
    loading.hidden = true;
  } catch (e) {
    console.error("VRM load failed:", e);
    loading.hidden = false;
    const msg = (e && (e.message || e.toString())) || "unknown error";
    loading.textContent = "3D preview failed: " + msg + " — download the .vrm instead.";
  }
}

function closeVRMModal() {
  $("#vrm-modal").hidden = true;
  document.body.style.overflow = "";
  if (vrmViewer && vrmViewer.disposeVRM) vrmViewer.disposeVRM();
}

boot();
