# -*- coding: utf-8 -*-
"""Standard 2 Chinese (二年级华文) Data-Driven Interactive Concept Lab."""

LAB_HTML_S2_BC = """
<style>
.s2bc-wrap .s2bc-stage { display: flex; gap: 14px; align-items: center; background: #fff; border: 1.5px solid var(--line, #e2e8f0); border-radius: 14px; padding: 12px; margin: 10px 0; }
.s2bc-wrap .s2bc-eq { font-size: 1.15rem; font-weight: 900; color: var(--accent-dark, #b91c1c); margin-bottom: 6px; }
.s2bc-wrap .s2bc-tone-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; margin: 10px 0; }
.s2bc-wrap .s2bc-tone-btn { border: 1.5px solid #cbd5e1; border-radius: 10px; background: #fff; padding: 8px 4px; text-align: center; cursor: pointer; font-family: inherit; }
.s2bc-wrap .s2bc-tone-btn.active { background: var(--accent, #dc2626); border-color: var(--accent-dark, #b91c1c); color: #fff; }
.s2bc-wrap .s2bc-tone-py { font-size: 1.05rem; font-weight: 900; }
.s2bc-wrap .s2bc-tone-ch { font-size: 1.25rem; font-weight: 900; margin-top: 2px; }
.s2bc-wrap .s2bc-flip-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 10px; }
.s2bc-wrap .s2bc-flip-card { border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 12px; background: #fff; cursor: pointer; text-align: left; font-family: inherit; width: 100%; }
.s2bc-wrap .s2bc-flip-card.open { background: var(--accent-soft, #fef2f2); border-color: var(--accent, #dc2626); }
.s2bc-wrap .s2bc-cat-pill { display: inline-block; font-size: 0.7rem; font-weight: 800; padding: 2px 7px; border-radius: 999px; background: #fee2e2; color: #991b1b; margin-bottom: 5px; }
@media (max-width: 780px) { .s2bc-wrap .s2bc-flip-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 680px) {
  .s2bc-wrap .s2bc-stage { flex-direction: column; text-align: center; }
  .s2bc-wrap .s2bc-tone-grid { grid-template-columns: repeat(2, 1fr); }
  .s2bc-wrap .s2bc-flip-grid { grid-template-columns: 1fr; }
}
</style>
<div class="lab-grid s2bc-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>部首拼字与田字格探索器</h3>
      <p>挑选字族与不同<b>部首</b>，拼出新字并观察田字格字形、笔画与例句！</p>
    </div>
    <div class="lab-presets" id="s2bc-fam-tabs"></div>
    <div class="lab-presets" id="s2bc-rad-btns"></div>
    <div class="s2bc-stage" id="s2bc-rad-stage"></div>
    <div class="lab-readout" id="s2bc-rad-info"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>汉语拼音四声调训练器（ā á ǎ à）</h3>
      <p>切换音节与四声调，看懂<b>声调升降曲线</b>并辨别同音不同调的汉字！</p>
    </div>
    <div class="lab-presets" id="s2bc-tone-sets"></div>
    <div class="s2bc-tone-grid" id="s2bc-tone-btns"></div>
    <div id="s2bc-tone-svg" style="text-align:center;margin:8px 0;"></div>
    <div class="lab-readout" id="s2bc-tone-info"></div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>量词 · 形近字 · 多音字翻翻卡</h3>
      <p>先在心里想答案，再点击卡片核对记忆口诀！</p>
    </div>
    <div class="lab-presets" id="s2bc-flip-ctrls"></div>
    <div class="s2bc-flip-grid" id="s2bc-flip-grid"></div>
  </section>
</div>
"""

LAB_JS_S2_BC = """
const s2BcDefault = {
  radicals: [
    {
      base: '青', base_pinyin: 'qīng', base_meaning: '绿色、年轻',
      combos: [
        { radical: '氵', rad_name: '三点水（与水有关）', char: '清', pinyin: 'qīng', strokes: 11, words: '清水、清楚', sentence: '小河里的水真清澈。' },
        { radical: '讠', rad_name: '言字旁（与说话有关）', char: '请', pinyin: 'qǐng', strokes: 10, words: '请问、请客', sentence: '请问洗手间在哪里？' },
        { radical: '日', rad_name: '日字旁（与太阳有关）', char: '晴', pinyin: 'qíng', strokes: 12, words: '晴天、晴朗', sentence: '今天是个大晴天。' },
        { radical: '忄', rad_name: '竖心旁（与心情有关）', char: '情', pinyin: 'qíng', strokes: 11, words: '心情、事情', sentence: '我的心情很愉快。' }
      ]
    },
    {
      base: '巴', base_pinyin: 'bā', base_meaning: '盼望、尾巴',
      combos: [
        { radical: '扌', rad_name: '提手旁（与动作有关）', char: '把', pinyin: 'bǎ', strokes: 7, words: '把手、一把伞', sentence: '请把雨伞放在门边。' },
        { radical: '父', rad_name: '父字头（与长辈有关）', char: '爸', pinyin: 'bà', strokes: 8, words: '爸爸', sentence: '爸爸每天送我上学。' },
        { radical: '口', rad_name: '口字旁（与语气有关）', char: '吧', pinyin: 'ba', strokes: 7, words: '好吧、走吧', sentence: '我们一起去图书馆吧！' },
        { radical: '爪', rad_name: '爪字旁（与爬行有关）', char: '爬', pinyin: 'pá', strokes: 8, words: '爬山、爬树', sentence: '小乌龟慢慢地往前爬。' }
      ]
    }
  ],
  tones: [
    {
      base: 'ma',
      forms: [
        { tone: 1, pinyin: 'mā', char: '妈', word: '妈妈' },
        { tone: 2, pinyin: 'má', char: '麻', word: '麻雀' },
        { tone: 3, pinyin: 'mǎ', char: '马', word: '小马' },
        { tone: 4, pinyin: 'mà', char: '骂', word: '责骂' }
      ]
    },
    {
      base: 'ba',
      forms: [
        { tone: 1, pinyin: 'bā', char: '八', word: '八个' },
        { tone: 2, pinyin: 'bá', char: '拔', word: '拔河' },
        { tone: 3, pinyin: 'bǎ', char: '把', word: '一把尺' },
        { tone: 4, pinyin: 'bà', char: '爸', word: '爸爸' }
      ]
    },
    {
      base: 'shu',
      forms: [
        { tone: 1, pinyin: 'shū', char: '书', word: '故事书' },
        { tone: 2, pinyin: 'shú', char: '熟', word: '成熟' },
        { tone: 3, pinyin: 'shǔ', char: '鼠', word: '松鼠' },
        { tone: 4, pinyin: 'shù', char: '树', word: '大树' }
      ]
    },
    {
      base: 'shi',
      forms: [
        { tone: 1, pinyin: 'shī', char: '师', word: '老师' },
        { tone: 2, pinyin: 'shí', char: '十', word: '十个' },
        { tone: 3, pinyin: 'shǐ', char: '使', word: '使用' },
        { tone: 4, pinyin: 'shì', char: '事', word: '故事' }
      ]
    }
  ],
  flip_cards: [
    { category: '量词', front: '一（　）小鸟', back: '只（一只小鸟）', tip: '常用在小型动物：一只猫、一只鸟。' },
    { category: '量词', front: '一（　）铅笔', back: '支（一支铅笔）', tip: '常用在细长条状物品：一支笔、一支歌。' },
    { category: '量词', front: '一（　）大树', back: '棵（一棵大树）', tip: '植物多用「棵」：一棵树、一棵草。' },
    { category: '形近字', front: '晴 vs 清', back: '日字旁=晴天；三点水=清水', tip: '看部首记字义最不容易写错！' },
    { category: '形近字', front: '已 vs 己', back: '已经（半封口）· 自己（全开口）', tip: '口诀：自己开口，已经半封！' },
    { category: '多音字', front: '行（xíng / háng）', back: '行走 (xíng) · 银行 (háng)', tip: '读句子想意思，再选正确读音。' }
  ]
};

const s2BcState = {
  cfg: s2BcDefault,
  famIdx: 0,
  radIdx: 0,
  toneSetIdx: 0,
  toneIdx: 0,
  catIdx: 0,
  cats: ['全部'],
  opened: {}
};

function s2BcTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2BcEsc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function s2BcSpeak(text) {
  try {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined') {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(String(text || ''));
      u.lang = 'zh-CN';
      u.rate = 0.88;
      window.speechSynthesis.speak(u);
      return true;
    }
  } catch (e) {}
  s2BcTone(580, 0.07);
  return false;
}
function s2BcGetCfg() {
  const raw = (typeof DATA !== 'undefined' && DATA && DATA.meta && DATA.meta.lab_config) || {};
  return {
    radicals: (Array.isArray(raw.radicals) && raw.radicals.length) ? raw.radicals : s2BcDefault.radicals,
    tones: (Array.isArray(raw.tones) && raw.tones.length) ? raw.tones : s2BcDefault.tones,
    flip_cards: (Array.isArray(raw.flip_cards) && raw.flip_cards.length) ? raw.flip_cards : s2BcDefault.flip_cards
  };
}
function s2BcTianzigeSvg(ch) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" style="width:110px;height:110px;flex-shrink:0;">` +
    `<rect x="4" y="4" width="112" height="112" rx="6" fill="#fffdf7" stroke="#dc2626" stroke-width="2.4"/>` +
    `<line x1="60" y1="4" x2="60" y2="116" stroke="#fca5a5" stroke-width="1.3" stroke-dasharray="4,3"/>` +
    `<line x1="4" y1="60" x2="116" y2="60" stroke="#fca5a5" stroke-width="1.3" stroke-dasharray="4,3"/>` +
    `<line x1="4" y1="4" x2="116" y2="116" stroke="#fecaca" stroke-width="1" stroke-dasharray="3,3"/>` +
    `<line x1="116" y1="4" x2="4" y2="116" stroke="#fecaca" stroke-width="1" stroke-dasharray="3,3"/>` +
    `<text x="60" y="83" font-size="68" font-weight="700" font-family="KaiTi, STKaiti, PingFang SC, serif" fill="#0f172a" text-anchor="middle">${s2BcEsc(ch)}</text>` +
    `</svg>`;
}
function s2BcRenderRadical() {
  const fams = s2BcState.cfg.radicals;
  if (s2BcState.famIdx >= fams.length) s2BcState.famIdx = 0;
  const fam = fams[s2BcState.famIdx];
  const combos = Array.isArray(fam.combos) && fam.combos.length ? fam.combos : s2BcDefault.radicals[0].combos;
  if (s2BcState.radIdx >= combos.length) s2BcState.radIdx = 0;
  const cur = combos[s2BcState.radIdx];

  document.getElementById('s2bc-fam-tabs').innerHTML = fams.map((f, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2BcState.famIdx ? 'active' : ''}" onclick="s2BcPickFam(${idx})">「${s2BcEsc(f.base)}」字族</button>`
  ).join('');

  document.getElementById('s2bc-rad-btns').innerHTML = combos.map((c, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2BcState.radIdx ? 'active' : ''}" onclick="s2BcPickRad(${idx})">${s2BcEsc(c.radical)} + ${s2BcEsc(fam.base)} = ${s2BcEsc(c.char)}</button>`
  ).join('');

  document.getElementById('s2bc-rad-stage').innerHTML =
    s2BcTianzigeSvg(cur.char) +
    `<div style="flex:1;">` +
    `<div class="s2bc-eq">${s2BcEsc(cur.radical)} + ${s2BcEsc(fam.base)} ➔ ${s2BcEsc(cur.char)}（${s2BcEsc(cur.pinyin)}）</div>` +
    `<div style="font-size:0.84rem;color:#334155;margin-bottom:6px;"><b>部首：</b>${s2BcEsc(cur.rad_name || cur.radical)}${cur.strokes ? ' · 共 ' + s2BcEsc(cur.strokes) + ' 画' : ''}</div>` +
    `<button type="button" class="btn btn-soft btn-xs" onclick="s2BcSpeakCurrentChar()">🔊 朗读字词与例句</button>` +
    `</div>`;

  document.getElementById('s2bc-rad-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">组词</span><span class="ro-v big">${s2BcEsc(cur.words || '—')}</span></div>` +
    `<div class="ro-row"><span class="ro-k">例句</span><span class="ro-v">${s2BcEsc(cur.sentence || '—')}</span></div>`;
}
function s2BcPickFam(idx) { s2BcState.famIdx = idx; s2BcState.radIdx = 0; s2BcTone(560); s2BcRenderRadical(); }
function s2BcPickRad(idx) { s2BcState.radIdx = idx; s2BcTone(620); s2BcRenderRadical(); }
function s2BcSpeakCurrentChar() {
  const fam = s2BcState.cfg.radicals[s2BcState.famIdx] || s2BcDefault.radicals[0];
  const combos = Array.isArray(fam.combos) && fam.combos.length ? fam.combos : s2BcDefault.radicals[0].combos;
  const cur = combos[s2BcState.radIdx];
  if (cur) s2BcSpeak(`${cur.char}。${cur.words || ''}。${cur.sentence || ''}`);
}
function s2BcRenderTone() {
  const sets = s2BcState.cfg.tones;
  if (s2BcState.toneSetIdx >= sets.length) s2BcState.toneSetIdx = 0;
  const tSet = sets[s2BcState.toneSetIdx];
  const forms = Array.isArray(tSet.forms) && tSet.forms.length ? tSet.forms : s2BcDefault.tones[0].forms;
  if (s2BcState.toneIdx >= forms.length) s2BcState.toneIdx = 0;
  const cur = forms[s2BcState.toneIdx];

  document.getElementById('s2bc-tone-sets').innerHTML = sets.map((s, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2BcState.toneSetIdx ? 'active' : ''}" onclick="s2BcPickToneSet(${idx})">${s2BcEsc(s.base)}</button>`
  ).join('');

  const tNames = { 1: '一声 ˉ', 2: '二声 ˊ', 3: '三声 ˇ', 4: '四声 ˋ' };
  document.getElementById('s2bc-tone-btns').innerHTML = forms.map((f, idx) =>
    `<button type="button" class="s2bc-tone-btn ${idx === s2BcState.toneIdx ? 'active' : ''}" onclick="s2BcPickTone(${idx})">` +
    `<div style="font-size:0.72rem;opacity:0.85;">${tNames[f.tone] || (s2BcEsc(f.tone) + '声')}</div>` +
    `<div class="s2bc-tone-py">${s2BcEsc(f.pinyin)}</div>` +
    `<div class="s2bc-tone-ch">${s2BcEsc(f.char)}</div></button>`
  ).join('');

  const paths = {
    1: { d: 'M24,16 L156,16', lbl: '55 高平调（平平高高）' },
    2: { d: 'M24,42 L156,16', lbl: '35 高升调（往上扬起）' },
    3: { d: 'M24,46 Q78,64 156,28', lbl: '214 降升调（先降后升）' },
    4: { d: 'M24,14 L156,58', lbl: '51 全降调（干脆下降）' }
  };
  const pt = paths[cur.tone] || paths[1];
  document.getElementById('s2bc-tone-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 72" style="max-width:220px;width:100%;height:auto;display:block;margin:0 auto;">` +
    `<rect x="2" y="2" width="176" height="68" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.4"/>` +
    `<line x1="20" y1="16" x2="160" y2="16" stroke="#e2e8f0" stroke-dasharray="3,3"/>` +
    `<line x1="20" y1="36" x2="160" y2="36" stroke="#e2e8f0" stroke-dasharray="3,3"/>` +
    `<line x1="20" y1="56" x2="160" y2="56" stroke="#e2e8f0" stroke-dasharray="3,3"/>` +
    `<path d="${pt.d}" fill="none" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/>` +
    `</svg>`;

  document.getElementById('s2bc-tone-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">当前读音</span><span class="ro-v big">${s2BcEsc(cur.pinyin)} · ${s2BcEsc(cur.char)}（${s2BcEsc(cur.word)}）</span></div>` +
    `<div class="ro-row"><span class="ro-k">调值口诀</span><span class="ro-v">${pt.lbl} <button type="button" class="btn btn-soft btn-xs" style="margin-left:6px;" onclick="s2BcSpeakCurrentTone()">🔊 朗读</button></span></div>`;
}
function s2BcPickToneSet(idx) { s2BcState.toneSetIdx = idx; s2BcState.toneIdx = 0; s2BcTone(540); s2BcRenderTone(); }
function s2BcPickTone(idx) { s2BcState.toneIdx = idx; s2BcTone(520 + idx * 55); s2BcRenderTone(); }
function s2BcSpeakCurrentTone() {
  const tSet = s2BcState.cfg.tones[s2BcState.toneSetIdx] || s2BcDefault.tones[0];
  const forms = Array.isArray(tSet.forms) && tSet.forms.length ? tSet.forms : s2BcDefault.tones[0].forms;
  const cur = forms[s2BcState.toneIdx];
  if (cur) s2BcSpeak(`${cur.char}，${cur.word || ''}`);
}
function s2BcRenderFlips() {
  const cards = s2BcState.cfg.flip_cards;
  const cats = ['全部'];
  cards.forEach(c => { if (c.category && cats.indexOf(c.category) < 0) cats.push(c.category); });
  s2BcState.cats = cats;
  if (s2BcState.catIdx >= cats.length) s2BcState.catIdx = 0;

  document.getElementById('s2bc-flip-ctrls').innerHTML =
    cats.map((ct, idx) =>
      `<button type="button" class="btn btn-soft btn-xs ${idx === s2BcState.catIdx ? 'active' : ''}" onclick="s2BcSetCat(${idx})">${s2BcEsc(ct)}</button>`
    ).join('') +
    `<button type="button" class="btn btn-soft btn-xs" onclick="s2BcFlipAll(true)">全部翻开</button>` +
    `<button type="button" class="btn btn-soft btn-xs" onclick="s2BcFlipAll(false)">全部盖上</button>`;

  const curCat = cats[s2BcState.catIdx];
  let html = '';
  cards.forEach((c, idx) => {
    if (curCat !== '全部' && c.category !== curCat) return;
    const isOpen = !!s2BcState.opened[idx];
    html += `<button type="button" class="s2bc-flip-card ${isOpen ? 'open' : ''}" onclick="s2BcToggleFlip(${idx})">` +
      (c.category ? `<div class="s2bc-cat-pill">${s2BcEsc(c.category)}</div>` : '') +
      `<div style="font-size:1rem;font-weight:900;color:#0f172a;">${s2BcEsc(c.front)}</div>` +
      (isOpen
        ? `<div style="margin-top:8px;padding-top:6px;border-top:1px dashed #fca5a5;font-size:0.86rem;"><div style="font-weight:900;color:#b91c1c;">✓ ${s2BcEsc(c.back)}</div><div style="color:#475569;margin-top:3px;">💡 ${s2BcEsc(c.tip || '')}</div></div>`
        : `<div style="margin-top:6px;font-size:0.78rem;color:#64748b;">点击翻看解析 ▸</div>`) +
      `</button>`;
  });
  document.getElementById('s2bc-flip-grid').innerHTML = html;
}
function s2BcSetCat(idx) { s2BcState.catIdx = idx; s2BcTone(520); s2BcRenderFlips(); }
function s2BcToggleFlip(idx) { s2BcState.opened[idx] = !s2BcState.opened[idx]; s2BcTone(600); s2BcRenderFlips(); }
function s2BcFlipAll(flag) {
  s2BcState.cfg.flip_cards.forEach((_, idx) => { s2BcState.opened[idx] = !!flag; });
  s2BcTone(560);
  s2BcRenderFlips();
}
function initConceptLab() {
  s2BcState.cfg = s2BcGetCfg();
  s2BcState.famIdx = 0;
  s2BcState.radIdx = 0;
  s2BcState.toneSetIdx = 0;
  s2BcState.toneIdx = 0;
  s2BcState.catIdx = 0;
  s2BcState.opened = {};
  s2BcRenderRadical();
  s2BcRenderTone();
  s2BcRenderFlips();
}
"""

S2_BC_LABS = {
    "s2_bc_lab": (LAB_HTML_S2_BC, LAB_JS_S2_BC),
}
