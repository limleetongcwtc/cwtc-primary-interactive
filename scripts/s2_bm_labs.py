# -*- coding: utf-8 -*-
"""Standard 2 Bahasa Melayu (二年级国文) Data-Driven Interactive Concept Lab."""

LAB_HTML_S2_BM = """
<style>
.s2bm-wrap .s2bm-eq-box { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 8px; padding: 14px; background: #fffbeb; border: 1.5px solid #fcd34d; border-radius: 14px; margin: 10px 0; }
.s2bm-wrap .s2bm-pill { padding: 6px 12px; border-radius: 10px; font-weight: 900; font-size: 1rem; border: 1.5px solid; }
.s2bm-wrap .s2bm-affix { background: #fef3c7; border-color: #d97706; color: #92400e; }
.s2bm-wrap .s2bm-root { background: #dbeafe; border-color: #2563eb; color: #1e40af; }
.s2bm-wrap .s2bm-result { background: #dcfce7; border-color: #059669; color: #065f46; font-size: 1.15rem; }
.s2bm-wrap .s2bm-svo-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin: 10px 0; }
.s2bm-wrap .s2bm-col { border: 1.5px solid var(--line, #e2e8f0); border-radius: 12px; padding: 8px; background: #f8fafc; }
.s2bm-wrap .s2bm-col-head { font-size: 0.78rem; font-weight: 900; margin-bottom: 6px; padding: 2px 7px; border-radius: 6px; display: inline-block; }
.s2bm-wrap .s2bm-col-items { display: flex; flex-wrap: wrap; gap: 5px; }
.s2bm-wrap .s2bm-word { border: 1.5px solid #cbd5e1; background: #fff; border-radius: 8px; padding: 5px 9px; font-size: 0.82rem; font-weight: 800; cursor: pointer; font-family: inherit; }
.s2bm-wrap .s2bm-word.sel { color: #fff; border-color: transparent; }
.s2bm-wrap .s2bm-preview { padding: 12px; background: #fff; border: 2px solid var(--accent, #d97706); border-radius: 12px; font-size: 1.02rem; font-weight: 900; min-height: 52px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 8px; }
.s2bm-wrap .s2bm-tok { padding: 3px 8px; border-radius: 7px; }
@media (max-width: 680px) { .s2bm-wrap .s2bm-svo-grid { grid-template-columns: 1fr; } }
</style>
<div class="lab-grid s2bm-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">Makmal 1</span>
      <h3>Makmal Tatabahasa (Kata Dasar → Kata Berimbuhan)</h3>
      <p>Pilih kata dasar untuk melihat pembentukan imbuhan, peraturan ejaan dan ayat contoh!</p>
    </div>
    <div class="lab-presets" id="s2bm-cat-tabs"></div>
    <div class="lab-presets" id="s2bm-root-btns"></div>
    <div class="s2bm-eq-box" id="s2bm-eq-box"></div>
    <div class="lab-readout" id="s2bm-tr-info"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">Makmal 2</span>
      <h3 id="s2bm-svo-title">Pembina Ayat SVO (Bina Ayat)</h3>
      <p id="s2bm-svo-inst">Pilih satu kad daripada setiap lajur (Siapa + Buat Apa + Apa + Di Mana)!</p>
    </div>
    <div class="s2bm-svo-grid" id="s2bm-svo-grid"></div>
    <div class="s2bm-preview" id="s2bm-svo-preview"></div>
    <div class="lab-presets">
      <button type="button" class="btn btn-primary btn-xs" onclick="s2BmAutoSample()">🎲 Ayat Contoh (Auto)</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2BmClearSvo()">↺ Kosongkan</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2BmSpeakSvo()">🔊 Baca Ayat</button>
    </div>
    <div class="lab-readout" id="s2bm-svo-status"></div>
  </section>
</div>
"""

LAB_JS_S2_BM = """
const s2BmDefault = {
  transforms: [
    { category: 'Imbuhan Awalan', root: 'baca', affix: 'mem-', result: 'membaca', rule: "Huruf awal 'b' menerima imbuhan mem- (meN- + baca → membaca).", sentence: 'Ali membaca buku cerita di perpustakaan.', zh_hint: '阅读' },
    { category: 'Imbuhan Awalan', root: 'tulis', affix: 'men-', result: 'menulis', rule: "Huruf awal 't' digugurkan menjadi 'n' (meN- + tulis → menulis).", sentence: 'Siti menulis karangan di dalam bilik darjah.', zh_hint: '写' },
    { category: 'Imbuhan Awalan', root: 'sapu', affix: 'meny-', result: 'menyapu', rule: "Huruf awal 's' digugurkan menjadi 'ny' (meN- + sapu → menyapu).", sentence: 'Kakak menyapu lantai rumah setiap pagi.', zh_hint: '扫' },
    { category: 'Imbuhan Awalan', root: 'masak', affix: 'me-', result: 'memasak', rule: "Huruf awal 'm' menerima imbuhan me- (meN- + masak → memasak).", sentence: 'Ibu memasak nasi lemak di dapur.', zh_hint: '煮' },
    { category: 'Imbuhan Awalan', root: 'main', affix: 'ber-', result: 'bermain', rule: "Imbuhan awalan ber- + kata dasar 'main' → bermain.", sentence: 'Adik bermain bola di padang sekolah.', zh_hint: '玩' },
    { category: 'Imbuhan Awalan', root: 'cuci', affix: 'men-', result: 'mencuci', rule: "Huruf awal 'c' menerima imbuhan men- (meN- + cuci → mencuci).", sentence: 'Bapa mencuci kereta baharu di halaman rumah.', zh_hint: '洗' }
  ],
  svo: {
    title: 'Pembina Ayat SVO (Bina Ayat)',
    instruction: 'Pilih satu kad daripada setiap lajur (Siapa + Buat Apa + Apa + Di Mana) untuk membina ayat lengkap!',
    columns: [
      { label: 'Siapa (Subjek)', items: ['Ali', 'Siti', 'Ibu', 'Bapa'] },
      { label: 'Buat Apa (Kata Kerja)', items: ['membaca', 'menyapu', 'memasak', 'mencuci'] },
      { label: 'Apa (Objek)', items: ['buku cerita', 'lantai rumah', 'nasi lemak', 'kereta baharu'] },
      { label: 'Di Mana (Keterangan)', items: ['di ruang tamu.', 'di dapur.', 'di halaman rumah.', 'di perpustakaan.'] }
    ],
    sample_combos: [
      [0, 0, 0, 3],
      [1, 1, 1, 0],
      [2, 2, 2, 1],
      [3, 3, 3, 2]
    ]
  }
};

const s2BmColColors = [
  { bg: '#dbeafe', fg: '#1e40af', solid: '#2563eb' },
  { bg: '#fef3c7', fg: '#92400e', solid: '#d97706' },
  { bg: '#dcfce7', fg: '#166534', solid: '#059669' },
  { bg: '#f3e8ff', fg: '#6b21a8', solid: '#7c3aed' }
];
const s2BmState = { cfg: s2BmDefault, catIdx: 0, cats: ['Semua'], trIdx: 0, picked: [], samplePtr: 0 };

function s2BmTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2BmEsc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function s2BmSpeak(text) {
  try {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined') {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(String(text || ''));
      u.lang = 'ms-MY';
      u.rate = 0.88;
      window.speechSynthesis.speak(u);
      return true;
    }
  } catch (e) {}
  s2BmTone(580, 0.07);
  return false;
}
function s2BmGetCfg() {
  const raw = (typeof DATA !== 'undefined' && DATA && DATA.meta && DATA.meta.lab_config) || {};
  return {
    transforms: (Array.isArray(raw.transforms) && raw.transforms.length) ? raw.transforms : s2BmDefault.transforms,
    svo: (raw.svo && Array.isArray(raw.svo.columns) && raw.svo.columns.length) ? raw.svo : s2BmDefault.svo
  };
}
function s2BmFilteredIndices() {
  const list = s2BmState.cfg.transforms;
  const activeCat = s2BmState.cats[s2BmState.catIdx];
  const idxs = [];
  list.forEach((tr, i) => {
    if (activeCat === 'Semua' || tr.category === activeCat) idxs.push(i);
  });
  return idxs.length ? idxs : [0];
}
function s2BmRenderTransform() {
  const list = s2BmState.cfg.transforms;
  const cats = ['Semua'];
  list.forEach(t => { if (t.category && cats.indexOf(t.category) < 0) cats.push(t.category); });
  s2BmState.cats = cats;
  if (s2BmState.catIdx >= cats.length) s2BmState.catIdx = 0;

  document.getElementById('s2bm-cat-tabs').innerHTML = cats.length > 2
    ? cats.map((c, i) => `<button type="button" class="btn btn-soft btn-xs ${i === s2BmState.catIdx ? 'active' : ''}" onclick="s2BmPickCat(${i})">${s2BmEsc(c)}</button>`).join('')
    : '';

  const visible = s2BmFilteredIndices();
  if (visible.indexOf(s2BmState.trIdx) < 0) s2BmState.trIdx = visible[0];

  document.getElementById('s2bm-root-btns').innerHTML = visible.map(idx => {
    const tr = list[idx];
    return `<button type="button" class="btn btn-soft btn-xs ${idx === s2BmState.trIdx ? 'active' : ''}" onclick="s2BmPickTr(${idx})">${s2BmEsc(tr.root)}</button>`;
  }).join('');

  const cur = list[s2BmState.trIdx] || list[0];
  document.getElementById('s2bm-eq-box').innerHTML =
    `<span class="s2bm-pill s2bm-affix">${s2BmEsc(cur.affix || '')}</span>` +
    `<span style="font-weight:900;">+</span>` +
    `<span class="s2bm-pill s2bm-root">${s2BmEsc(cur.root)}</span>` +
    `<span style="font-weight:900;">➔</span>` +
    `<span class="s2bm-pill s2bm-result">${s2BmEsc(cur.result)}</span>` +
    `<button type="button" class="btn btn-soft btn-xs" onclick="s2BmSpeakCurrentTr()">🔊 Baca</button>`;

  document.getElementById('s2bm-tr-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">Peraturan</span><span class="ro-v">${s2BmEsc(cur.rule || '—')}</span></div>` +
    `<div class="ro-row"><span class="ro-k">Ayat Contoh</span><span class="ro-v big">${s2BmEsc(cur.sentence || '—')}</span></div>` +
    (cur.zh_hint ? `<div class="ro-row"><span class="ro-k">华文提示</span><span class="ro-v">${s2BmEsc(cur.zh_hint)}</span></div>` : '');
}
function s2BmPickCat(idx) { s2BmState.catIdx = idx; s2BmTone(520); s2BmRenderTransform(); }
function s2BmPickTr(idx) { s2BmState.trIdx = idx; s2BmTone(600); s2BmRenderTransform(); }
function s2BmSpeakCurrentTr() {
  const cur = s2BmState.cfg.transforms[s2BmState.trIdx];
  if (cur) s2BmSpeak(`${cur.result}. ${cur.sentence || ''}`);
}
function s2BmRenderSvo() {
  const svo = s2BmState.cfg.svo;
  document.getElementById('s2bm-svo-title').textContent = svo.title || 'Pembina Ayat SVO (Bina Ayat)';
  document.getElementById('s2bm-svo-inst').textContent = svo.instruction || 'Pilih satu kad daripada setiap lajur!';

  const cols = svo.columns;
  while (s2BmState.picked.length < cols.length) s2BmState.picked.push(null);

  document.getElementById('s2bm-svo-grid').innerHTML = cols.map((col, cIdx) => {
    const pal = s2BmColColors[cIdx % s2BmColColors.length];
    const items = Array.isArray(col.items) ? col.items : [];
    const btns = items.map((txt, iIdx) => {
      const sel = s2BmState.picked[cIdx] === iIdx;
      const st = sel ? `background:${pal.solid};color:#fff;` : '';
      return `<button type="button" class="s2bm-word ${sel ? 'sel' : ''}" style="${st}" onclick="s2BmPickSvo(${cIdx},${iIdx})">${s2BmEsc(txt)}</button>`;
    }).join('');
    return `<div class="s2bm-col">` +
      `<div class="s2bm-col-head" style="background:${pal.bg};color:${pal.fg};">${s2BmEsc(col.label)}</div>` +
      `<div class="s2bm-col-items">${btns}</div></div>`;
  }).join('');

  const toks = [];
  let filled = 0;
  cols.forEach((col, cIdx) => {
    const pick = s2BmState.picked[cIdx];
    const pal = s2BmColColors[cIdx % s2BmColColors.length];
    if (pick !== null && pick !== undefined && col.items && col.items[pick] !== undefined) {
      filled++;
      toks.push(`<span class="s2bm-tok" style="background:${pal.bg};color:${pal.fg};">${s2BmEsc(col.items[pick])}</span>`);
    } else {
      toks.push(`<span class="s2bm-tok" style="background:#f1f5f9;color:#94a3b8;border:1px dashed #cbd5e1;">[${s2BmEsc(col.label)}]</span>`);
    }
  });
  document.getElementById('s2bm-svo-preview').innerHTML = toks.join(' ');

  let msg = `Pilih lagi ${cols.length - filled} bahagian untuk melengkapkan ayat.`;
  if (filled === cols.length) {
    const fullText = cols.map((c, idx) => c.items[s2BmState.picked[idx]]).join(' ').trim();
    const samples = Array.isArray(svo.sample_combos) ? svo.sample_combos : [];
    const isSample = samples.some(sc => Array.isArray(sc) && sc.length === cols.length && sc.every((v, k) => v === s2BmState.picked[k]));
    const startsCap = /^[A-Z]/.test(fullText);
    const endsDot = /[.!?]$/.test(fullText);
    msg = isSample
      ? '✨ Ayat mantap & logik! Lengkap dengan huruf besar dan noktah (.)'
      : `✓ Ayat lengkap dibina (${startsCap ? 'Huruf besar ✓' : 'Semak huruf besar'} · ${endsDot ? 'Noktah ✓' : 'Tambah noktah'})`;
  }
  document.getElementById('s2bm-svo-status').innerHTML =
    `<div class="ro-row"><span class="ro-k">Semakan</span><span class="ro-v">${msg}</span></div>`;
}
function s2BmPickSvo(cIdx, iIdx) {
  s2BmState.picked[cIdx] = iIdx;
  s2BmTone(520 + cIdx * 45);
  s2BmRenderSvo();
}
function s2BmAutoSample() {
  const svo = s2BmState.cfg.svo;
  const samples = Array.isArray(svo.sample_combos) && svo.sample_combos.length
    ? svo.sample_combos
    : [svo.columns.map(() => 0)];
  const combo = samples[s2BmState.samplePtr % samples.length];
  s2BmState.samplePtr++;
  s2BmState.picked = svo.columns.map((c, idx) => {
    const v = combo[idx] || 0;
    return v < (c.items || []).length ? v : 0;
  });
  s2BmTone(640);
  s2BmRenderSvo();
}
function s2BmClearSvo() {
  s2BmState.picked = s2BmState.cfg.svo.columns.map(() => null);
  s2BmTone(400);
  s2BmRenderSvo();
}
function s2BmSpeakSvo() {
  const cols = s2BmState.cfg.svo.columns;
  const parts = [];
  cols.forEach((c, idx) => {
    const p = s2BmState.picked[idx];
    if (p !== null && p !== undefined && c.items && c.items[p] !== undefined) parts.push(c.items[p]);
  });
  if (parts.length) s2BmSpeak(parts.join(' '));
}
function initConceptLab() {
  s2BmState.cfg = s2BmGetCfg();
  s2BmState.catIdx = 0;
  s2BmState.trIdx = 0;
  s2BmState.samplePtr = 0;
  s2BmState.picked = s2BmState.cfg.svo.columns.map(() => null);
  s2BmRenderTransform();
  s2BmRenderSvo();
}
"""

S2_BM_LABS = {
    "s2_bm_lab": (LAB_HTML_S2_BM, LAB_JS_S2_BM),
}
