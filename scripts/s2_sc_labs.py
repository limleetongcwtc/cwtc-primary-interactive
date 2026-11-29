# -*- coding: utf-8 -*-
"""Standard 2 Science (二年级科学) Data-Driven Interactive Concept Lab."""

LAB_HTML_S2_SC = """
<style>
.s2sc-wrap .s2sc-cards { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin: 10px 0; }
.s2sc-wrap .s2sc-card { border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 12px; background: #fff; cursor: pointer; text-align: left; transition: border-color 0.15s, background 0.15s; width: 100%; font-family: inherit; }
.s2sc-wrap .s2sc-card:hover { border-color: var(--accent, #2563eb); }
.s2sc-wrap .s2sc-card.flipped { background: var(--accent-soft, #eff6ff); border-color: var(--accent, #2563eb); }
.s2sc-wrap .s2sc-card-top { display: flex; align-items: center; gap: 8px; font-weight: 900; font-size: 0.94rem; color: var(--ink, #14212b); }
.s2sc-wrap .s2sc-card-grp { display: inline-block; font-size: 0.7rem; font-weight: 800; padding: 2px 7px; border-radius: 999px; background: #e2e8f0; color: #334155; margin-bottom: 5px; }
.s2sc-wrap .s2sc-card-back { margin-top: 8px; padding-top: 8px; border-top: 1px dashed #94a3b8; font-size: 0.82rem; color: #1e293b; line-height: 1.5; }
.s2sc-wrap .s2sc-card-hint { margin-top: 6px; font-size: 0.76rem; color: var(--muted, #556575); }
.s2sc-wrap .s2sc-buckets { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin: 10px 0; }
.s2sc-wrap .s2sc-buckets.cols-1 { grid-template-columns: 1fr; }
.s2sc-wrap .s2sc-bucket { border: 2px dashed #94a3b8; border-radius: 12px; padding: 10px; background: #f8fafc; min-height: 92px; cursor: pointer; }
.s2sc-wrap .s2sc-bucket.target { border-style: solid; border-color: var(--accent, #2563eb); background: var(--accent-soft, #eff6ff); }
.s2sc-wrap .s2sc-bucket-title { font-weight: 900; font-size: 0.86rem; margin-bottom: 6px; }
.s2sc-wrap .s2sc-bucket-items { display: flex; flex-wrap: wrap; gap: 6px; }
.s2sc-wrap .s2sc-bank { display: flex; flex-wrap: wrap; gap: 6px; padding: 10px; background: #fff; border: 1.5px solid var(--line, #e2e8f0); border-radius: 12px; margin-bottom: 10px; min-height: 48px; }
.s2sc-wrap .s2sc-chip { border: 1.5px solid #94a3b8; background: #fff; border-radius: 9px; padding: 5px 10px; font-weight: 800; font-size: 0.84rem; cursor: pointer; font-family: inherit; }
.s2sc-wrap .s2sc-chip.ok { background: #ecfdf5; border-color: #059669; color: #065f46; }
.s2sc-wrap .s2sc-chip.err { background: #fef2f2; border-color: #dc2626; color: #991b1b; }
.s2sc-wrap .s2sc-exp-stage { display: flex; gap: 14px; align-items: center; background: #f8fafc; border: 1.5px solid var(--line, #e2e8f0); border-radius: 14px; padding: 14px; margin-top: 10px; }
.s2sc-wrap .s2sc-exp-icon { font-size: 2.6rem; min-width: 60px; text-align: center; }
.s2sc-wrap .s2sc-badge { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.74rem; font-weight: 900; margin-bottom: 4px; }
.s2sc-wrap .s2sc-badge.ok { background: #dcfce7; color: #166534; }
.s2sc-wrap .s2sc-badge.warn { background: #fef3c7; color: #92400e; }
.s2sc-wrap .s2sc-badge.err { background: #fee2e2; color: #991b1b; }
@media (max-width: 680px) {
  .s2sc-wrap .s2sc-cards, .s2sc-wrap .s2sc-buckets { grid-template-columns: 1fr; }
  .s2sc-wrap .s2sc-exp-stage { flex-direction: column; text-align: center; }
}
</style>
<div class="lab-grid s2sc-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3 id="s2sc-title">概念思维导图与翻转知识卡</h3>
      <p>按主题筛选，点击卡片翻看<b>科学定义</b>与<b>生活实例</b>！</p>
    </div>
    <div class="lab-presets" id="s2sc-grp-filters"></div>
    <div class="s2sc-cards" id="s2sc-cards"></div>
    <div class="lab-readout" id="s2sc-cards-stat"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3 id="s2sc-cls-title">科学分类挑战</h3>
      <p id="s2sc-cls-inst">先点击目标分类箱，再点击下方卡片归类！</p>
    </div>
    <div class="s2sc-buckets" id="s2sc-buckets"></div>
    <div class="s2sc-bank" id="s2sc-bank"></div>
    <div class="lab-presets">
      <button type="button" class="btn btn-primary btn-xs" onclick="s2ScCheckClassify()">✓ 检查分类</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ScResetClassify()">↺ 重置分类</button>
    </div>
    <div class="q-feedback" id="s2sc-cls-fb"></div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3 id="s2sc-exp-title">互动科学实验观察台</h3>
      <p id="s2sc-exp-prompt">点击切换不同实验条件，观察实验结果与科学结论！</p>
    </div>
    <div class="lab-presets" id="s2sc-exp-tabs"></div>
    <div class="s2sc-exp-stage" id="s2sc-exp-stage"></div>
  </section>
</div>
"""

LAB_JS_S2_SC = """
const s2ScDefault = {
  title: '二年级科学 · 单元概念思维导图',
  cards: [
    { group: '科学程序技能', icon: '👀', term: '观察 (Memerhati)', summary: '运用视觉、听觉、嗅觉、味觉和触觉收集资料。', example: '用放大镜观察叶片的脉络与颜色。' },
    { group: '科学程序技能', icon: '🗂️', term: '分类 (Mengelas)', summary: '根据物体的相同点与不同点把它们分组。', example: '把动物分成卵生动物与胎生动物。' },
    { group: '科学程序技能', icon: '📏', term: '测量与应用数目', summary: '使用标准工具（直尺、秤、量筒）准确测量。', example: '用直尺测量绿豆幼苗的高度（cm）。' },
    { group: '人类成长', icon: '🧒', term: '人类的成长变化', summary: '从婴儿到成人，体型、身高和体重会不断增加。', example: '比较二年级和幼儿园时的脚印与衣服尺码。' },
    { group: '动物繁殖', icon: '🐣', term: '卵生与胎生', summary: '动物通过产卵（卵生）或直接产下幼儿（胎生）延续后代。', example: '青蛙与海龟产卵；小猫与大象胎生。' },
    { group: '植物成长', icon: '🌱', term: '植物的基本需求', summary: '植物需要水、空气和阳光才能健康成长。', example: '把幼苗放在窗边并每天适量浇水。' }
  ],
  classify: {
    title: '科学分类挑战：卵生动物 vs 胎生动物',
    instruction: '先点击上方目标分类箱，再点击下方动物卡片进行归类（点击箱内卡片可移回）！',
    groups: [
      { id: 'g0', label: '🥚 卵生动物（产卵）', color: '#2563eb' },
      { id: 'g1', label: '🍼 胎生动物（产下幼儿）', color: '#059669' }
    ],
    items: [
      { label: '🐦 麻雀', group: 'g0' },
      { label: '🐸 青蛙', group: 'g0' },
      { label: '🐢 海龟', group: 'g0' },
      { label: '🐱 小猫', group: 'g1' },
      { label: '🐘 大象', group: 'g1' },
      { label: '🐬 海豚', group: 'g1' }
    ]
  },
  experiment: {
    title: '互动小实验：植物生长需要什么？',
    prompt: '点击切换实验条件，观察 7 天后幼苗的变化与科学结论！',
    cases: [
      { label: '☀️ 阳光 + 💧 浇水 + 🌬️ 空气', icon: '🌱', status: 'ok', result: '幼苗茁壮成长，叶片翠绿挺拔！', conclusion: '植物生长需要水、空气和阳光三种基本需求。' },
      { label: '🌑 黑暗箱 + 💧 浇水', icon: '🥀', status: 'warn', result: '幼苗叶片变黄、茎部细弱无力。', conclusion: '缺少阳光，植物无法顺利制造食物。' },
      { label: '☀️ 阳光 + 🚫 不浇水', icon: '🍂', status: 'err', result: '土壤干裂，幼苗枯萎干死。', conclusion: '水是植物存活必不可少的基本需求。' }
    ]
  }
};

const s2ScState = {
  cfg: s2ScDefault,
  activeGroupIdx: 0,
  groupsList: ['全部'],
  flipped: {},
  targetBucket: 0,
  placements: {},
  checked: false,
  expIdx: 0
};

function s2ScTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2ScEsc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function s2ScGetCfg() {
  const raw = (typeof DATA !== 'undefined' && DATA && DATA.meta && DATA.meta.lab_config) || {};
  return {
    title: raw.title || s2ScDefault.title,
    cards: (Array.isArray(raw.cards) && raw.cards.length) ? raw.cards : s2ScDefault.cards,
    classify: (raw.classify && Array.isArray(raw.classify.groups) && raw.classify.groups.length && Array.isArray(raw.classify.items) && raw.classify.items.length)
      ? raw.classify : s2ScDefault.classify,
    experiment: (raw.experiment && Array.isArray(raw.experiment.cases) && raw.experiment.cases.length)
      ? raw.experiment : s2ScDefault.experiment
  };
}
function s2ScRenderCards() {
  const cfg = s2ScState.cfg;
  document.getElementById('s2sc-title').textContent = cfg.title;
  const grpSet = ['全部'];
  cfg.cards.forEach(c => { if (c.group && grpSet.indexOf(c.group) < 0) grpSet.push(c.group); });
  s2ScState.groupsList = grpSet;
  if (s2ScState.activeGroupIdx >= grpSet.length) s2ScState.activeGroupIdx = 0;

  document.getElementById('s2sc-grp-filters').innerHTML = grpSet.map((g, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2ScState.activeGroupIdx ? 'active' : ''}" onclick="s2ScSetGroup(${idx})">${s2ScEsc(g)}</button>`
  ).join('');

  const activeName = grpSet[s2ScState.activeGroupIdx];
  let html = '';
  cfg.cards.forEach((c, idx) => {
    if (activeName !== '全部' && c.group !== activeName) return;
    const isFlip = !!s2ScState.flipped[idx];
    html += `<button type="button" class="s2sc-card ${isFlip ? 'flipped' : ''}" onclick="s2ScFlipCard(${idx})">` +
      (c.group ? `<div class="s2sc-card-grp">${s2ScEsc(c.group)}</div>` : '') +
      `<div class="s2sc-card-top"><span>${s2ScEsc(c.icon || '🔬')}</span><span>${s2ScEsc(c.term)}</span></div>` +
      (isFlip
        ? `<div class="s2sc-card-back"><div><b>要点：</b>${s2ScEsc(c.summary)}</div><div style="margin-top:4px;color:#0f766e;"><b>例子：</b>${s2ScEsc(c.example || '—')}</div></div>`
        : `<div class="s2sc-card-hint">点击翻看概念解析 ▸</div>`) +
      `</button>`;
  });
  document.getElementById('s2sc-cards').innerHTML = html;
  const revCount = Object.keys(s2ScState.flipped).filter(k => s2ScState.flipped[k]).length;
  document.getElementById('s2sc-cards-stat').innerHTML =
    `<div class="ro-row"><span class="ro-k">学习进度</span><span class="ro-v big">已翻阅 ${revCount} / ${cfg.cards.length} 张概念卡</span></div>`;
}
function s2ScSetGroup(idx) {
  s2ScState.activeGroupIdx = idx;
  s2ScTone(540);
  s2ScRenderCards();
}
function s2ScFlipCard(idx) {
  s2ScState.flipped[idx] = !s2ScState.flipped[idx];
  s2ScTone(600);
  s2ScRenderCards();
}
function s2ScGrpId(g, idx) {
  return (g && g.id != null && g.id !== '') ? g.id : ('g' + idx);
}
function s2ScRenderClassify() {
  const cls = s2ScState.cfg.classify;
  document.getElementById('s2sc-cls-title').textContent = cls.title || '科学分类挑战';
  document.getElementById('s2sc-cls-inst').textContent = cls.instruction || '先点击目标分类箱，再点击下方卡片归类！';
  const bucketsEl = document.getElementById('s2sc-buckets');
  bucketsEl.classList.toggle('cols-1', cls.groups.length === 1);

  bucketsEl.innerHTML = cls.groups.map((g, gIdx) => {
    const gid = s2ScGrpId(g, gIdx);
    const isTarget = gIdx === s2ScState.targetBucket;
    let chips = '';
    cls.items.forEach((it, iIdx) => {
      if (s2ScState.placements[iIdx] === gid) {
        let st = '';
        if (s2ScState.checked) st = (it.group === gid) ? ' ok' : ' err';
        chips += `<button type="button" class="s2sc-chip${st}" onclick="event.stopPropagation();s2ScUnplace(${iIdx})">${s2ScEsc(it.label)} ×</button>`;
      }
    });
    return `<div class="s2sc-bucket ${isTarget ? 'target' : ''}" onclick="s2ScPickBucket(${gIdx})">` +
      `<div class="s2sc-bucket-title" style="color:${s2ScEsc(g.color || '#1e293b')};">${s2ScEsc(g.label)}${isTarget ? ' ◂' : ''}</div>` +
      `<div class="s2sc-bucket-items">${chips || '<span style="font-size:0.78rem;color:#94a3b8;">点击卡片放入此处</span>'}</div></div>`;
  }).join('');

  let bank = '';
  cls.items.forEach((it, iIdx) => {
    if (s2ScState.placements[iIdx] === undefined) {
      bank += `<button type="button" class="s2sc-chip" onclick="s2ScPlaceItem(${iIdx})">${s2ScEsc(it.label)}</button>`;
    }
  });
  document.getElementById('s2sc-bank').innerHTML = bank || '<span style="font-size:0.82rem;color:#059669;font-weight:800;">所有卡片已归类，请点击「检查分类」！</span>';
}
function s2ScPickBucket(gIdx) {
  s2ScState.targetBucket = gIdx;
  s2ScTone(500);
  s2ScRenderClassify();
}
function s2ScPlaceItem(iIdx) {
  const grp = s2ScState.cfg.classify.groups[s2ScState.targetBucket];
  if (!grp) return;
  s2ScState.placements[iIdx] = s2ScGrpId(grp, s2ScState.targetBucket);
  s2ScState.checked = false;
  document.getElementById('s2sc-cls-fb').textContent = '';
  s2ScTone(580);
  s2ScRenderClassify();
}
function s2ScUnplace(iIdx) {
  delete s2ScState.placements[iIdx];
  s2ScState.checked = false;
  document.getElementById('s2sc-cls-fb').textContent = '';
  s2ScTone(420);
  s2ScRenderClassify();
}
function s2ScCheckClassify() {
  const cls = s2ScState.cfg.classify;
  const placedCnt = Object.keys(s2ScState.placements).length;
  const fb = document.getElementById('s2sc-cls-fb');
  if (placedCnt < cls.items.length) {
    fb.className = 'q-feedback warn';
    fb.textContent = `还有 ${cls.items.length - placedCnt} 张卡片未分类，请全部归类后再检查！`;
    return;
  }
  s2ScState.checked = true;
  let correct = 0;
  cls.items.forEach((it, idx) => {
    if (s2ScState.placements[idx] === it.group) correct++;
  });
  s2ScRenderClassify();
  if (correct === cls.items.length) {
    fb.className = 'q-feedback ok';
    fb.textContent = `🎉 全部正确（${correct} / ${cls.items.length}）！分类小达人！`;
    if (typeof playSuccess === 'function') playSuccess();
  } else {
    fb.className = 'q-feedback err';
    fb.textContent = `答对 ${correct} / ${cls.items.length} 题，红色卡片放错箱子了，点击移回再试！`;
    if (typeof playError === 'function') playError();
  }
}
function s2ScResetClassify() {
  s2ScState.placements = {};
  s2ScState.checked = false;
  document.getElementById('s2sc-cls-fb').textContent = '';
  s2ScTone(400);
  s2ScRenderClassify();
}
function s2ScRenderExp() {
  const exp = s2ScState.cfg.experiment;
  document.getElementById('s2sc-exp-title').textContent = exp.title || '互动科学实验观察台';
  document.getElementById('s2sc-exp-prompt').textContent = exp.prompt || '点击切换实验条件观察变化！';
  if (s2ScState.expIdx >= exp.cases.length) s2ScState.expIdx = 0;

  document.getElementById('s2sc-exp-tabs').innerHTML = exp.cases.map((c, idx) =>
    `<button type="button" class="btn btn-soft btn-xs ${idx === s2ScState.expIdx ? 'active' : ''}" onclick="s2ScPickExp(${idx})">${s2ScEsc(c.label)}</button>`
  ).join('');

  const cur = exp.cases[s2ScState.expIdx];
  const st = cur.status === 'err' ? 'err' : (cur.status === 'warn' ? 'warn' : 'ok');
  const stLbl = st === 'ok' ? '正常成长 / 理想条件' : (st === 'warn' ? '发育不良 / 缺少条件' : '实验失败 / 严重缺水');
  document.getElementById('s2sc-exp-stage').innerHTML =
    `<div class="s2sc-exp-icon">${s2ScEsc(cur.icon || '🔬')}</div>` +
    `<div style="flex:1;">` +
    `<div class="s2sc-badge ${st}">${stLbl}</div>` +
    `<div style="font-weight:900;font-size:0.98rem;margin-bottom:4px;">观察结果：${s2ScEsc(cur.result)}</div>` +
    `<div style="font-size:0.86rem;color:#334155;">🔬 <b>科学结论：</b>${s2ScEsc(cur.conclusion)}</div>` +
    `</div>`;
}
function s2ScPickExp(idx) {
  s2ScState.expIdx = idx;
  s2ScTone(600);
  s2ScRenderExp();
}
function initConceptLab() {
  s2ScState.cfg = s2ScGetCfg();
  s2ScState.activeGroupIdx = 0;
  s2ScState.flipped = {};
  s2ScState.placements = {};
  s2ScState.checked = false;
  s2ScState.expIdx = 0;
  s2ScRenderCards();
  s2ScRenderClassify();
  s2ScRenderExp();
}
"""

S2_SC_LABS = {
    "s2_sc_lab": (LAB_HTML_S2_SC, LAB_JS_S2_SC),
}
