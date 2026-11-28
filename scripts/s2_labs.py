# -*- coding: utf-8 -*-
"""Standard 2 (二年级) Interactive Concept Labs HTML & JS."""

LAB_HTML_S2_WHOLE_1000 = """
<div class="lab-grid">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>百位 · 十位 · 个位积木建构器（1000 以内）</h3>
      <p>点击箭头调整三个数位，实时看见<b>百格块</b>、<b>中文文字</b>、<b>数位分析</b>与<b>数值分析</b>！</p>
    </div>
    <div class="pv-builder" style="grid-template-columns:repeat(3,1fr);">
      <div class="pv-col"><div class="pv-place">百位</div><button class="pv-step" onclick="s2PvStep(0,1)">▲</button><div class="pv-digit" id="s2pv-0">6</div><button class="pv-step" onclick="s2PvStep(0,-1)">▼</button><div class="pv-val" id="s2pv-v0">600</div></div>
      <div class="pv-col"><div class="pv-place">十位</div><button class="pv-step" onclick="s2PvStep(1,1)">▲</button><div class="pv-digit" id="s2pv-1">0</div><button class="pv-step" onclick="s2PvStep(1,-1)">▼</button><div class="pv-val" id="s2pv-v1">0</div></div>
      <div class="pv-col"><div class="pv-place">个位</div><button class="pv-step" onclick="s2PvStep(2,1)">▲</button><div class="pv-digit" id="s2pv-2">5</div><button class="pv-step" onclick="s2PvStep(2,-1)">▼</button><div class="pv-val" id="s2pv-v2">5</div></div>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="s2PvSet([6,0,5])">605</button>
      <button class="btn btn-soft btn-xs" onclick="s2PvSet([3,4,8])">348</button>
      <button class="btn btn-soft btn-xs" onclick="s2PvSet([7,1,9])">719</button>
      <button class="btn btn-soft btn-xs" onclick="s2PvSet([9,0,2])">902</button>
      <button class="btn btn-soft btn-xs" onclick="s2PvRand()">🎲 随机三位数</button>
    </div>
    <div id="s2pv-blocks" style="display:flex;flex-wrap:wrap;gap:6px;align-items:flex-end;padding:10px;background:#fff;border:1.5px solid var(--line);border-radius:12px;margin-bottom:10px;min-height:66px;"></div>
    <div class="lab-readout" id="s2pv-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>十位 &amp; 百位近似值演示器</h3>
      <p>输入任意三位数，一眼看懂「四舍（0–4）」还是「五入（5–9）」！</p>
    </div>
    <div class="round-controls">
      <label>数目：<input type="number" id="s2rl-num" value="495" min="10" max="999" oninput="s2UpdateRound()"></label>
      <div class="round-btns" id="s2rl-btns">
        <button class="btn btn-soft btn-xs active" onclick="s2SetRound(10,this)">十位近似值</button>
        <button class="btn btn-soft btn-xs" onclick="s2SetRound(100,this)">百位近似值</button>
      </div>
    </div>
    <div class="round-visual" id="s2rl-visual"></div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>算珠盘怎么看？一秒读懂上下珠</h3>
      <p>点击下面范例，观察<b>上珠（代表 5）</b>与<b>下珠（每颗代表 1）</b>靠向中间横梁时如何组成三位数！</p>
    </div>
    <div class="eq-demo-tabs">
      <button class="btn btn-soft btn-xs active" onclick="s2ShowAbacusDemo(2,6,4,this)">264（下2 · 上1下1 · 下4）</button>
      <button class="btn btn-soft btn-xs" onclick="s2ShowAbacusDemo(7,0,5,this)">705（上1下2 · 空位0 · 上1）</button>
      <button class="btn btn-soft btn-xs" onclick="s2ShowAbacusDemo(8,0,6,this)">806（上1下3 · 空位0 · 上1下1）</button>
      <button class="btn btn-soft btn-xs" onclick="s2ShowAbacusDemo(1,7,3,this)">173（下1 · 上1下2 · 下3）</button>
    </div>
    <div class="eq-demo-stage" id="s2-abacus-stage"></div>
  </section>
</div>
"""

LAB_JS_S2_WHOLE_1000 = """
let s2Pv = [6, 0, 5];
let s2RlPlace = 10;

function s2NumZh(n) {
  const cn = ['零','一','二','三','四','五','六','七','八','九'];
  const h = Math.floor(n / 100), t = Math.floor((n % 100) / 10), o = n % 10;
  let s = '';
  if (h) s += cn[h] + '百';
  if (t) s += cn[t] + '十';
  else if (h && o) s += '零';
  if (o) s += cn[o];
  return s || '零';
}
function renderS2Pv() {
  const [h, t, o] = s2Pv;
  const n = h * 100 + t * 10 + o;
  [h, t, o].forEach((d, i) => {
    document.getElementById('s2pv-' + i).textContent = d;
    document.getElementById('s2pv-v' + i).textContent = d * [100, 10, 1][i];
  });
  let blk = '';
  for (let i = 0; i < h; i++) blk += `<div style="width:42px;height:42px;background:#e0f2fe;border:1.5px solid #0284c7;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:0.75rem;font-weight:900;color:#0369a1;">100</div>`;
  for (let i = 0; i < t; i++) blk += `<div style="width:12px;height:42px;background:#fef3c7;border:1.5px solid #d97706;border-radius:4px;"></div>`;
  for (let i = 0; i < o; i++) blk += `<div style="width:12px;height:12px;background:#dcfce7;border:1.5px solid #16a34a;border-radius:3px;"></div>`;
  document.getElementById('s2pv-blocks').innerHTML = blk || '<span style="color:var(--muted)">0</span>';
  const valParts = [h*100, t*10, o].filter(v => v > 0).join(' + ') || '0';
  document.getElementById('s2pv-readout').innerHTML = `
    <div class="ro-row"><span class="ro-k">数字</span><span class="ro-v big">${n}</span></div>
    <div class="ro-row"><span class="ro-k">文字</span><span class="ro-v">${s2NumZh(n)}</span></div>
    <div class="ro-row"><span class="ro-k">数位分析</span><span class="ro-v">${h} 个百 + ${t} 个十 + ${o} 个一</span></div>
    <div class="ro-row"><span class="ro-k">数值分析</span><span class="ro-v">${valParts}</span></div>
  `;
}
function s2PvStep(i, d) {
  let v = (s2Pv[i] + d + 10) % 10;
  if (i === 0 && v === 0) v = d > 0 ? 1 : 9;
  s2Pv[i] = v;
  playTone(520 + i * 60, 0.06);
  renderS2Pv();
}
function s2PvSet(arr) { s2Pv = [...arr]; playTone(600, 0.06); renderS2Pv(); }
function s2PvRand() { s2Pv = [Math.floor(Math.random()*9)+1, Math.floor(Math.random()*10), Math.floor(Math.random()*10)]; playTone(650, 0.06); renderS2Pv(); }
function s2SetRound(p, btn) {
  s2RlPlace = p;
  document.querySelectorAll('#s2rl-btns button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  playTone(540, 0.06);
  s2UpdateRound();
}
function s2UpdateRound() {
  const raw = Math.max(0, Math.min(999, parseInt(document.getElementById('s2rl-num').value || '0', 10)));
  const s = String(raw).padStart(3, '0');
  const targetIdx = s2RlPlace === 10 ? 1 : 0;
  const checkIdx = targetIdx + 1;
  const chk = Number(s[checkIdx]);
  const up = chk >= 5;
  const ans = Math.round(raw / s2RlPlace) * s2RlPlace;
  const boxes = s.split('').map((ch, idx) => {
    let cls = 'rd-box', tip = '';
    if (idx === targetIdx) { cls += ' rd-target'; tip = '目标位'; }
    else if (idx === checkIdx) { cls += up ? ' rd-up' : ' rd-down'; tip = '看这位'; }
    else if (idx > checkIdx) { cls += ' rd-zero'; tip = '变 0'; }
    return `<div class="${cls}"><div class="rd-ch">${ch}</div><div class="rd-tip">${tip}</div></div>`;
  }).join('');
  document.getElementById('s2rl-visual').innerHTML = `
    <div class="rd-row">${boxes}</div>
    <div class="rd-explain ${up ? 'is-up' : 'is-down'}">
      <div><strong>${s2RlPlace === 10 ? '十位' : '百位'}近似值</strong>：看右边一位 <b>${chk}</b> → ${up ? '<b>≥ 5，进位！</b>' : '<b>≤ 4，舍去！</b>'}</div>
      <div class="rd-result">${raw} ≈ <span>${ans}</span></div>
    </div>
  `;
}
function s2ShowAbacusDemo(h, t, o, btn) {
  if (btn) { btn.parentElement.querySelectorAll('button').forEach(b => b.classList.remove('active')); btn.classList.add('active'); playTone(580, 0.06); }
  const desc = (d) => `${d >= 5 ? '上珠 1 颗(5)' : '上珠 0 颗'} + 下珠 ${d % 5} 颗(${d % 5}) = <b>${d}</b>`;
  document.getElementById('s2-abacus-stage').innerHTML = `
    <div class="demo-title">算珠盘读数：${h}${t}${o}</div>
    <ol class="demo-steps">
      <li>百位：${desc(h)} → 数值 ${h*100}</li>
      <li>十位：${desc(t)} → 数值 ${t*10}</li>
      <li>个位：${desc(o)} → 数值 ${o}</li>
      <li>合起来 = <b>${h*100 + t*10 + o}</b> ✓</li>
    </ol>
  `;
}
function initConceptLab() { renderS2Pv(); s2UpdateRound(); s2ShowAbacusDemo(2,6,4); }
"""

LAB_HTML_S2_ADD_SUB = """
<div class="lab-grid">
  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>三位数竖式进位 / 借位步进模拟器</h3>
      <p>输入任意两个 1000 以内的数目，切换<b>加法（进位）</b>或<b>减法（借位）</b>，一步一步看懂个位 → 十位 → 百位如何计算！</p>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:14px;">
      <label style="font-weight:800;font-size:0.88rem;">第一个数：<input type="number" id="as-a" value="425" min="0" max="999" class="q-input q-input-sm" style="width:90px;" oninput="updateAsLab()"></label>
      <div class="choice-row" id="as-op-row">
        <button class="choice-btn selected" onclick="setAsOp('+',this)">➕ 加法（进位）</button>
        <button class="choice-btn" onclick="setAsOp('-',this)">➖ 减法（借位）</button>
      </div>
      <label style="font-weight:800;font-size:0.88rem;">第二个数：<input type="number" id="as-b" value="178" min="0" max="999" class="q-input q-input-sm" style="width:90px;" oninput="updateAsLab()"></label>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="setAsPreset(425,178,'+')">425 + 178（两次进位）</button>
      <button class="btn btn-soft btn-xs" onclick="setAsPreset(264,9,'+')">264 + 9（对齐个位）</button>
      <button class="btn btn-soft btn-xs" onclick="setAsPreset(708,126,'-')">708 − 126（十位是 0 借位）</button>
      <button class="btn btn-soft btn-xs" onclick="setAsPreset(500,247,'-')">500 − 247（连续借位）</button>
    </div>
    <div id="as-stage" style="display:grid;grid-template-columns:220px 1fr;gap:16px;align-items:start;"></div>
  </section>
</div>
"""

LAB_JS_S2_ADD_SUB = """
let asOp = '+';
function setAsOp(op, btn) {
  asOp = op;
  document.querySelectorAll('#as-op-row button').forEach(b => b.classList.remove('selected'));
  if (btn) btn.classList.add('selected');
  playTone(560, 0.06);
  updateAsLab();
}
function setAsPreset(a, b, op) {
  document.getElementById('as-a').value = a;
  document.getElementById('as-b').value = b;
  asOp = op;
  const btns = document.querySelectorAll('#as-op-row button');
  btns[0].classList.toggle('selected', op === '+');
  btns[1].classList.toggle('selected', op === '-');
  playTone(600, 0.06);
  updateAsLab();
}
function updateAsLab() {
  let a = Math.max(0, Math.min(999, parseInt(document.getElementById('as-a').value || '0', 10)));
  let b = Math.max(0, Math.min(999, parseInt(document.getElementById('as-b').value || '0', 10)));
  if (asOp === '-' && a < b) { [a, b] = [b, a]; }
  const ans = asOp === '+' ? a + b : a - b;
  const aH = Math.floor(a/100), aT = Math.floor((a%100)/10), aO = a%10;
  const bH = Math.floor(b/100), bT = Math.floor((b%100)/10), bO = b%10;
  const steps = [];
  let topHint = '';
  if (asOp === '+') {
    const oSum = aO + bO, c1 = Math.floor(oSum / 10), oDig = oSum % 10;
    const tSum = aT + bT + c1, c2 = Math.floor(tSum / 10), tDig = tSum % 10;
    const hSum = aH + bH + c2;
    steps.push(`个位：${aO} + ${bO} = ${oSum}${c1 ? ` → 写 ${oDig}，进 ${c1} 到十位` : ''}`);
    steps.push(`十位：${aT} + ${bT}${c1 ? ' + 进位1' : ''} = ${tSum}${c2 ? ` → 写 ${tDig}，进 ${c2} 到百位` : ''}`);
    steps.push(`百位：${aH} + ${bH}${c2 ? ' + 进位1' : ''} = ${hSum}`);
    topHint = `<span style="color:#dc2626;font-size:0.85rem;">${c2 ? '进1 ' : '&nbsp;&nbsp;'}${c1 ? '进1' : '&nbsp;&nbsp;'}</span>`;
  } else {
    let o = aO, t = aT, h = aH;
    let b1 = 0, b2 = 0;
    if (o < bO) { b1 = 1; o += 10; t -= 1; }
    steps.push(`个位：${b1 ? `不够减，向十位借 1 → ${o} − ${bO} = ${o - bO}` : `${o} − ${bO} = ${o - bO}`}`);
    if (t < bT) { b2 = 1; t += 10; h -= 1; }
    steps.push(`十位：${b2 ? `不够减，向百位借 1 → ${t} − ${bT} = ${t - bT}` : `${t} − ${bT} = ${t - bT}`}`);
    steps.push(`百位：${h} − ${bH} = ${h - bH}`);
    topHint = `<span style="color:#dc2626;font-size:0.85rem;">${b2 ? '借1 ' : ''}${b1 ? '借1' : ''}</span>`;
  }
  document.getElementById('as-stage').innerHTML = `
    <div style="background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:16px;font-family:monospace;font-size:1.55rem;font-weight:900;text-align:right;line-height:1.45;">
      <div style="min-height:20px;text-align:center;">${topHint}</div>
      <div>${String(a).padStart(4, ' ').replace(/ /g, '&nbsp;')}</div>
      <div style="border-bottom:3px solid var(--ink);padding-bottom:4px;">${asOp}${String(b).padStart(3, ' ').replace(/ /g, '&nbsp;')}</div>
      <div style="color:var(--accent-dark);padding-top:4px;">${ans}</div>
    </div>
    <div class="eq-demo-stage">
      <div class="demo-title">${a} ${asOp} ${b} = ${ans}</div>
      <ol class="demo-steps">${steps.map(s => `<li>${s}</li>`).join('')}</ol>
    </div>
  `;
}
function initConceptLab() { updateAsLab(); }
"""

LAB_HTML_S2_MUL_DIV = """
<div class="lab-grid">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>乘法点阵与连加实验室</h3>
      <p>拖动滑块看<b>几组 × 每组几个</b>如何变成点阵、连加算式与乘法算式！</p>
    </div>
    <div class="frac-sliders">
      <label>组数（几份）: <b id="md-g-val">4</b> 组 <input type="range" id="md-g" min="1" max="9" value="4" oninput="updateMulLab()"></label>
      <label>每组个数: <b id="md-p-val">5</b> 个 <input type="range" id="md-p" min="1" max="10" value="5" oninput="updateMulLab()"></label>
    </div>
    <div id="md-array" style="display:flex;flex-wrap:wrap;gap:6px;margin:10px 0;"></div>
    <div class="lab-readout" id="md-mul-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>除法平均分与余数实验室</h3>
      <p>把总数平均分到每个盘子里，一眼看懂<b>商（每盘几个）</b>与<b>余数（剩下几个）</b>！</p>
    </div>
    <div class="frac-sliders">
      <label>总数（被除数）: <b id="dv-tot-val">23</b> 颗 <input type="range" id="dv-tot" min="2" max="45" value="23" oninput="updateDivLab()"></label>
      <label>平均分成（除数）: <b id="dv-grp-val">5</b> 组 <input type="range" id="dv-grp" min="2" max="9" value="5" oninput="updateDivLab()"></label>
    </div>
    <div id="dv-bowls" style="display:flex;flex-wrap:wrap;gap:6px;margin:10px 0;"></div>
    <div class="lab-readout" id="dv-readout"></div>
  </section>
</div>
"""

LAB_JS_S2_MUL_DIV = """
function updateMulLab() {
  const g = Number(document.getElementById('md-g').value);
  const p = Number(document.getElementById('md-p').value);
  document.getElementById('md-g-val').textContent = g;
  document.getElementById('md-p-val').textContent = p;
  let boxes = '';
  for (let i = 0; i < g; i++) {
    boxes += `<div style="padding:5px 8px;background:#eff6ff;border:1.5px solid #93c5fd;border-radius:9px;font-size:0.85rem;">${'🔵'.repeat(p)}</div>`;
  }
  document.getElementById('md-array').innerHTML = boxes;
  const repAdd = Array(g).fill(p).join(' + ');
  document.getElementById('md-mul-readout').innerHTML = `
    <div class="ro-row"><span class="ro-k">连加算式</span><span class="ro-v">${repAdd} = ${g * p}</span></div>
    <div class="ro-row"><span class="ro-k">乘法算式</span><span class="ro-v big">${g} × ${p} = ${g * p}</span></div>
    <div class="ro-row"><span class="ro-k">交换律</span><span class="ro-v">${p} × ${g} = ${g * p}</span></div>
  `;
}
function updateDivLab() {
  const tot = Number(document.getElementById('dv-tot').value);
  const grp = Number(document.getElementById('dv-grp').value);
  document.getElementById('dv-tot-val').textContent = tot;
  document.getElementById('dv-grp-val').textContent = grp;
  const q = Math.floor(tot / grp), r = tot % grp;
  let bowls = '';
  for (let i = 0; i < grp; i++) {
    bowls += `<div style="padding:5px 8px;background:#ecfdf5;border:1.5px solid #6ee7b7;border-radius:9px;font-size:0.82rem;font-weight:800;">第${i+1}组: ${'🟢'.repeat(q) || '0'}</div>`;
  }
  if (r > 0) bowls += `<div style="padding:5px 8px;background:#fef3c7;border:1.5px solid #fcd34d;border-radius:9px;font-size:0.82rem;font-weight:800;">余下: ${'🟠'.repeat(r)}</div>`;
  document.getElementById('dv-bowls').innerHTML = bowls;
  document.getElementById('dv-readout').innerHTML = `
    <div class="ro-row"><span class="ro-k">除法算式</span><span class="ro-v big">${tot} ÷ ${grp} = ${q}${r ? ' 余 ' + r : '（整除）'}</span></div>
    <div class="ro-row"><span class="ro-k">乘法验算</span><span class="ro-v">${q} × ${grp}${r ? ' + ' + r : ''} = ${tot} ✓</span></div>
  `;
}
function initConceptLab() { updateMulLab(); updateDivLab(); }
"""

S2_LABS = {
    "s2_whole_1000": (LAB_HTML_S2_WHOLE_1000, LAB_JS_S2_WHOLE_1000),
    "s2_add_sub": (LAB_HTML_S2_ADD_SUB, LAB_JS_S2_ADD_SUB),
    "s2_mul_div": (LAB_HTML_S2_MUL_DIV, LAB_JS_S2_MUL_DIV),
}
