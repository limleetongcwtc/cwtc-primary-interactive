# -*- coding: utf-8 -*-
"""Standard 2 English (二年级英文) Data-Driven Interactive Concept Lab."""

LAB_HTML_S2_ENG = """
<style>
.s2eng-wrap .s2eng-seg-stage { background: #f5f3ff; border: 1.5px solid #c4b5fd; border-radius: 14px; padding: 14px; text-align: center; margin: 10px 0; }
.s2eng-wrap .s2eng-word-head { font-size: 1.35rem; font-weight: 900; color: var(--accent-dark, #6d28d9); margin-bottom: 10px; }
.s2eng-wrap .s2eng-tiles { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-bottom: 10px; }
.s2eng-wrap .s2eng-tile { min-width: 52px; padding: 8px 12px; border-radius: 11px; border: 2px solid #cbd5e1; background: #fff; cursor: pointer; font-family: inherit; transition: transform 0.12s, background 0.12s; }
.s2eng-wrap .s2eng-tile.lit { background: var(--accent, #7c3aed); border-color: var(--accent-dark, #6d28d9); color: #fff; transform: translateY(-3px); }
.s2eng-wrap .s2eng-tile-txt { font-size: 1.2rem; font-weight: 900; }
.s2eng-wrap .s2eng-tile-dot { font-size: 0.72rem; font-weight: 900; opacity: 0.85; margin-top: 2px; }
.s2eng-wrap .s2eng-blend-bar { font-size: 0.92rem; font-weight: 800; color: #4c1d95; min-height: 22px; }
.s2eng-wrap .s2eng-sent-card { background: #fff; border: 2px solid var(--accent, #7c3aed); border-radius: 14px; padding: 16px; font-size: 1.15rem; font-weight: 800; text-align: center; margin: 10px 0; line-height: 1.6; }
.s2eng-wrap .s2eng-hi { background: #ede9fe; color: #5b21b6; padding: 2px 10px; border-radius: 8px; font-weight: 900; border: 1.5px solid #a78bfa; margin: 0 3px; }
</style>
<div class="lab-grid s2eng-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">Lab 1</span>
      <h3>Phonics Sound Board &amp; Phoneme Blender</h3>
      <p>Tap a sound pattern and word, then click <b>Segment &amp; Blend</b> or <b>Step Next</b> to blend each phoneme!</p>
    </div>
    <div class="lab-presets" id="s2eng-pat-tabs"></div>
    <div class="lab-presets" id="s2eng-word-btns"></div>
    <div class="s2eng-seg-stage" id="s2eng-seg-stage"></div>
    <div class="lab-presets" style="justify-content:center;">
      <button type="button" class="btn btn-primary btn-xs" onclick="s2EngListenWord()">🔊 Listen</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2EngPlayBlend()">▶ Segment &amp; Blend</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2EngStepNext()">Step Next ▸</button>
    </div>
    <div class="lab-readout" id="s2eng-ph-info"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">Lab 2</span>
      <h3>Grammar Rule Switcher</h3>
      <p>Choose a grammar topic and tap each subject/trigger to see how the target word changes in a live sentence!</p>
    </div>
    <div class="lab-presets" id="s2eng-gr-tabs"></div>
    <div class="lab-presets" id="s2eng-gr-triggers"></div>
    <div class="s2eng-sent-card" id="s2eng-sent-card"></div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2EngReadSentence()">🔊 Read Sentence</button>
    </div>
    <div class="lab-readout" id="s2eng-gr-info"></div>
  </section>
</div>
"""

LAB_JS_S2_ENG = """
const s2EngDefault = {
  phonics: [
    {
      pattern: 'sh', ipa: '/ʃ/', tip: "Put your finger on your lips and say 'shhh'!",
      words: [
        { word: 'ship', phonemes: ['sh', 'i', 'p'], icon: '🚢' },
        { word: 'shop', phonemes: ['sh', 'o', 'p'], icon: '🏪' },
        { word: 'fish', phonemes: ['f', 'i', 'sh'], icon: '🐟' }
      ]
    },
    {
      pattern: 'ch', ipa: '/tʃ/', tip: 'Sounds like a steam train: ch-ch-ch!',
      words: [
        { word: 'chip', phonemes: ['ch', 'i', 'p'], icon: '🍟' },
        { word: 'chin', phonemes: ['ch', 'i', 'n'], icon: '😊' },
        { word: 'lunch', phonemes: ['l', 'u', 'n', 'ch'], icon: '🍱' }
      ]
    },
    {
      pattern: 'th', ipa: '/θ/', tip: 'Put the tip of your tongue gently between your teeth.',
      words: [
        { word: 'thin', phonemes: ['th', 'i', 'n'], icon: '📏' },
        { word: 'bath', phonemes: ['b', 'a', 'th'], icon: '🛁' },
        { word: 'moth', phonemes: ['m', 'o', 'th'], icon: '🦋' }
      ]
    },
    {
      pattern: 'ai', ipa: '/eɪ/', tip: 'Long A vowel team: two vowels go walking, the first does the talking!',
      words: [
        { word: 'rain', phonemes: ['r', 'ai', 'n'], icon: '🌧️' },
        { word: 'train', phonemes: ['t', 'r', 'ai', 'n'], icon: '🚂' },
        { word: 'snail', phonemes: ['s', 'n', 'ai', 'l'], icon: '🐌' }
      ]
    },
    {
      pattern: 'ee', ipa: '/iː/', tip: 'Smile wide and say a long /ee/ sound!',
      words: [
        { word: 'tree', phonemes: ['t', 'r', 'ee'], icon: '🌳' },
        { word: 'sheep', phonemes: ['sh', 'ee', 'p'], icon: '🐑' },
        { word: 'green', phonemes: ['g', 'r', 'ee', 'n'], icon: '🟩' }
      ]
    },
    {
      pattern: 'oa', ipa: '/əʊ/', tip: 'Round your lips to make a long O sound!',
      words: [
        { word: 'boat', phonemes: ['b', 'oa', 't'], icon: '⛵' },
        { word: 'goat', phonemes: ['g', 'oa', 't'], icon: '🐐' },
        { word: 'coat', phonemes: ['c', 'oa', 't'], icon: '🧥' }
      ]
    }
  ],
  grammar: [
    {
      title: 'Verb to be (am / is / are)',
      rule: "Use 'am' with I; 'is' with He/She/It/singular; 'are' with We/You/They/plural.",
      cases: [
        { trigger: 'I', answer: 'am', before: 'I', after: 'a Standard 2 pupil.' },
        { trigger: 'He / She / It', answer: 'is', before: 'She', after: 'reading a storybook.' },
        { trigger: 'We / You / They', answer: 'are', before: 'They', after: 'playing in the park.' }
      ]
    },
    {
      title: 'Articles (a / an)',
      rule: "Use 'an' before vowel sounds (a, e, i, o, u); use 'a' before consonant sounds.",
      cases: [
        { trigger: 'apple (vowel a)', answer: 'an', before: 'I eat', after: 'apple every day.' },
        { trigger: 'umbrella (vowel u)', answer: 'an', before: 'She carries', after: 'umbrella.' },
        { trigger: 'book (consonant b)', answer: 'a', before: 'He reads', after: 'book.' }
      ]
    },
    {
      title: 'Has / Have',
      rule: "Use 'has' with He/She/It/singular; use 'have' with I/We/You/They/plural.",
      cases: [
        { trigger: 'I / You / We / They', answer: 'have', before: 'We', after: 'two pet rabbits.' },
        { trigger: 'He / She / Ali', answer: 'has', before: 'Ali', after: 'a blue bicycle.' }
      ]
    }
  ]
};

const s2EngState = {
  cfg: s2EngDefault,
  patIdx: 0,
  wordIdx: 0,
  litIdx: -1,
  blended: false,
  timers: [],
  grIdx: 0,
  caseIdx: 0
};

function s2EngTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2EngEsc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function s2EngSpeak(text, lang) {
  try {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined') {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(String(text || ''));
      u.lang = lang || 'en-GB';
      u.rate = 0.88;
      window.speechSynthesis.speak(u);
      return true;
    }
  } catch (e) {}
  s2EngTone(580, 0.07);
  return false;
}
function s2EngClearTimers() {
  s2EngState.timers.forEach(t => clearTimeout(t));
  s2EngState.timers = [];
}
function s2EngGetCfg() {
  const raw = (typeof DATA !== 'undefined' && DATA && DATA.meta && DATA.meta.lab_config) || {};
  return {
    phonics: (Array.isArray(raw.phonics) && raw.phonics.length) ? raw.phonics : s2EngDefault.phonics,
    grammar: (Array.isArray(raw.grammar) && raw.grammar.length) ? raw.grammar : s2EngDefault.grammar
  };
}
function s2EngCurrentWord() {
  const pats = s2EngState.cfg.phonics;
  const pat = pats[s2EngState.patIdx] || pats[0];
  const words = (Array.isArray(pat.words) && pat.words.length) ? pat.words : s2EngDefault.phonics[0].words;
  const w = words[s2EngState.wordIdx] || words[0];
  const phs = (Array.isArray(w.phonemes) && w.phonemes.length) ? w.phonemes : String(w.word || '').split('');
  return { pat, words, w, phs };
}
function s2EngRenderPhonics() {
  const pats = s2EngState.cfg.phonics;
  if (s2EngState.patIdx >= pats.length) s2EngState.patIdx = 0;
  const { pat, words, w, phs } = s2EngCurrentWord();
  if (s2EngState.wordIdx >= words.length) s2EngState.wordIdx = 0;

  document.getElementById('s2eng-pat-tabs').innerHTML = pats.map((p, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2EngState.patIdx ? 'active' : ''}" onclick="s2EngPickPat(${idx})">${s2EngEsc(p.pattern)} ${s2EngEsc(p.ipa || '')}</button>`
  ).join('');

  document.getElementById('s2eng-word-btns').innerHTML = words.map((wd, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2EngState.wordIdx ? 'active' : ''}" onclick="s2EngPickWord(${idx})">${s2EngEsc(wd.icon || '🔤')} ${s2EngEsc(wd.word)}</button>`
  ).join('');

  const tiles = phs.map((ph, idx) => {
    const lit = s2EngState.blended || s2EngState.litIdx === idx;
    const mark = String(ph).length > 1 ? '━━' : '●';
    return `<button type="button" class="s2eng-tile ${lit ? 'lit' : ''}" onclick="s2EngTapPhoneme(${idx})">` +
      `<div class="s2eng-tile-txt">${s2EngEsc(ph)}</div>` +
      `<div class="s2eng-tile-dot">${mark}</div></button>`;
  }).join('');

  let blendMsg = `Tap a phoneme tile or click Segment & Blend (${phs.length} sounds).`;
  if (s2EngState.blended) {
    blendMsg = `✨ Blended word: ${s2EngEsc(w.icon || '')} ${s2EngEsc(w.word)}!`;
  } else if (s2EngState.litIdx >= 0 && s2EngState.litIdx < phs.length) {
    blendMsg = `Sound ${s2EngState.litIdx + 1} / ${phs.length}: /${s2EngEsc(phs[s2EngState.litIdx])}/`;
  }

  document.getElementById('s2eng-seg-stage').innerHTML =
    `<div class="s2eng-word-head">${s2EngEsc(w.icon || '🔤')} ${s2EngEsc(w.word)}</div>` +
    `<div class="s2eng-tiles">${tiles}</div>` +
    `<div class="s2eng-blend-bar">${blendMsg}</div>`;

  document.getElementById('s2eng-ph-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">Pattern</span><span class="ro-v big">${s2EngEsc(pat.pattern)} ${s2EngEsc(pat.ipa || '')}</span></div>` +
    `<div class="ro-row"><span class="ro-k">Tip</span><span class="ro-v">${s2EngEsc(pat.tip || 'Blend each sound smoothly from left to right.')}</span></div>`;
}
function s2EngPickPat(idx) {
  s2EngClearTimers();
  s2EngState.patIdx = idx;
  s2EngState.wordIdx = 0;
  s2EngState.litIdx = -1;
  s2EngState.blended = false;
  s2EngTone(540);
  s2EngRenderPhonics();
}
function s2EngPickWord(idx) {
  s2EngClearTimers();
  s2EngState.wordIdx = idx;
  s2EngState.litIdx = -1;
  s2EngState.blended = false;
  s2EngTone(600);
  s2EngRenderPhonics();
}
function s2EngTapPhoneme(idx) {
  s2EngClearTimers();
  const { phs } = s2EngCurrentWord();
  s2EngState.litIdx = idx;
  s2EngState.blended = false;
  s2EngTone(500 + idx * 55);
  s2EngRenderPhonics();
  if (phs[idx]) s2EngSpeak(phs[idx], 'en-GB');
}
function s2EngListenWord() {
  const { w } = s2EngCurrentWord();
  s2EngSpeak(w.word, 'en-GB');
}
function s2EngStepNext() {
  s2EngClearTimers();
  const { phs, w } = s2EngCurrentWord();
  if (s2EngState.blended) {
    s2EngState.blended = false;
    s2EngState.litIdx = 0;
  } else if (s2EngState.litIdx + 1 < phs.length) {
    s2EngState.litIdx++;
  } else {
    s2EngState.litIdx = -1;
    s2EngState.blended = true;
    s2EngSpeak(w.word, 'en-GB');
  }
  s2EngTone(560);
  s2EngRenderPhonics();
}
function s2EngPlayBlend() {
  s2EngClearTimers();
  const { phs, w } = s2EngCurrentWord();
  s2EngState.blended = false;
  phs.forEach((_, idx) => {
    const t = setTimeout(() => {
      s2EngState.litIdx = idx;
      s2EngState.blended = false;
      s2EngTone(480 + idx * 60);
      s2EngRenderPhonics();
    }, idx * 420);
    s2EngState.timers.push(t);
  });
  const tEnd = setTimeout(() => {
    s2EngState.litIdx = -1;
    s2EngState.blended = true;
    s2EngRenderPhonics();
    s2EngSpeak(w.word, 'en-GB');
  }, phs.length * 420 + 180);
  s2EngState.timers.push(tEnd);
}
function s2EngRenderGrammar() {
  const topics = s2EngState.cfg.grammar;
  if (s2EngState.grIdx >= topics.length) s2EngState.grIdx = 0;
  const topic = topics[s2EngState.grIdx];
  const cases = (Array.isArray(topic.cases) && topic.cases.length) ? topic.cases : s2EngDefault.grammar[0].cases;
  if (s2EngState.caseIdx >= cases.length) s2EngState.caseIdx = 0;
  const cur = cases[s2EngState.caseIdx];

  document.getElementById('s2eng-gr-tabs').innerHTML = topics.map((tp, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2EngState.grIdx ? 'active' : ''}" onclick="s2EngPickGr(${idx})">${s2EngEsc(tp.title)}</button>`
  ).join('');

  document.getElementById('s2eng-gr-triggers').innerHTML = cases.map((cs, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2EngState.caseIdx ? 'active' : ''}" onclick="s2EngPickCase(${idx})">${s2EngEsc(cs.trigger)}</button>`
  ).join('');

  const before = cur.before ? s2EngEsc(cur.before) + ' ' : '';
  const after = cur.after ? ' ' + s2EngEsc(cur.after) : '';
  document.getElementById('s2eng-sent-card').innerHTML =
    `${before}<mark class="s2eng-hi">${s2EngEsc(cur.answer)}</mark>${after}`;

  document.getElementById('s2eng-gr-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">Rule</span><span class="ro-v">${s2EngEsc(topic.rule || '')}</span></div>` +
    `<div class="ro-row"><span class="ro-k">Match</span><span class="ro-v big">${s2EngEsc(cur.trigger)} ➔ ${s2EngEsc(cur.answer)}</span></div>`;
}
function s2EngPickGr(idx) { s2EngState.grIdx = idx; s2EngState.caseIdx = 0; s2EngTone(540); s2EngRenderGrammar(); }
function s2EngPickCase(idx) { s2EngState.caseIdx = idx; s2EngTone(620); s2EngRenderGrammar(); }
function s2EngReadSentence() {
  const topic = s2EngState.cfg.grammar[s2EngState.grIdx] || s2EngDefault.grammar[0];
  const cases = (Array.isArray(topic.cases) && topic.cases.length) ? topic.cases : s2EngDefault.grammar[0].cases;
  const cur = cases[s2EngState.caseIdx];
  if (cur) s2EngSpeak(`${cur.before || ''} ${cur.answer || ''} ${cur.after || ''}`.trim(), 'en-GB');
}
function initConceptLab() {
  s2EngClearTimers();
  s2EngState.cfg = s2EngGetCfg();
  s2EngState.patIdx = 0;
  s2EngState.wordIdx = 0;
  s2EngState.litIdx = -1;
  s2EngState.blended = false;
  s2EngState.grIdx = 0;
  s2EngState.caseIdx = 0;
  s2EngRenderPhonics();
  s2EngRenderGrammar();
}
"""

S2_ENG_LABS = {
    "s2_eng_lab": (LAB_HTML_S2_ENG, LAB_JS_S2_ENG),
}
