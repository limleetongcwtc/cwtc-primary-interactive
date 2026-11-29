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

LAB_HTML_S2_FRACTIONS_DECIMALS = """
<style>
.s2fd-wrap .s2fd-pair { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin: 10px 0; }
.s2fd-wrap .s2fd-box { background: #f8fafc; border: 1.5px solid var(--line, #e2e8f0); border-radius: 12px; padding: 10px; text-align: center; }
.s2fd-wrap .s2fd-box-title { font-size: 0.78rem; font-weight: 800; color: var(--muted, #556575); margin-bottom: 6px; }
.s2fd-wrap .s2fd-ctrl-row { display: flex; align-items: center; justify-content: center; gap: 6px; margin: 4px 0; font-size: 0.82rem; font-weight: 800; }
.s2fd-wrap .s2fd-step { width: 26px; height: 26px; border-radius: 8px; border: 1.5px solid #cbd5e1; background: #fff; font-weight: 900; cursor: pointer; font-size: 0.9rem; line-height: 1; }
.s2fd-wrap .s2fd-step:hover { border-color: var(--accent, #0d9488); color: var(--accent-dark, #0f766e); }
.s2fd-wrap .s2fd-svg-stage { display: flex; flex-direction: column; gap: 8px; margin: 10px 0; }
.s2fd-wrap .s2fd-svg-stage.is-pie { flex-direction: row; justify-content: space-around; align-items: center; flex-wrap: wrap; }
.s2fd-wrap .s2fd-svg-stage svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
.s2fd-wrap .s2fd-cmp-banner { display: flex; align-items: center; justify-content: center; gap: 14px; padding: 10px; background: var(--accent-soft, #f0fdfa); border: 1.5px solid var(--accent, #0d9488); border-radius: 12px; font-size: 1.15rem; font-weight: 900; color: var(--accent-dark, #0f766e); margin-bottom: 10px; }
.s2fd-wrap .s2fd-sym { font-size: 1.5rem; color: #dc2626; padding: 0 6px; }
.s2fd-wrap .s2fd-dec-grid { display: grid; grid-template-columns: repeat(10, 1fr); gap: 3px; margin: 10px 0; }
.s2fd-wrap .s2fd-dec-cell { border: 1.5px solid #94a3b8; border-radius: 6px; background: #fff; padding: 8px 0; font-size: 0.72rem; font-weight: 800; color: #475569; cursor: pointer; text-align: center; transition: background 0.15s; }
.s2fd-wrap .s2fd-dec-cell.on { background: var(--accent, #0d9488); border-color: var(--accent-dark, #0f766e); color: #fff; }
.s2fd-wrap .s2fd-dec-cell.disabled { background: #f1f5f9; color: #94a3b8; cursor: default; }
.s2fd-wrap .s2fd-dec-bar-b { display: grid; grid-template-columns: repeat(10, 1fr); gap: 3px; margin: 4px 0 10px; }
.s2fd-wrap .s2fd-dec-cell-b { height: 14px; border-radius: 4px; border: 1px solid #cbd5e1; background: #fff; }
.s2fd-wrap .s2fd-dec-cell-b.on { background: #2563eb; border-color: #1d4ed8; }
@media (max-width: 680px) { .s2fd-wrap .s2fd-pair { grid-template-columns: 1fr; } }
</style>
<div class="lab-grid s2fd-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>分数长条与圆饼对比器（1/2 – 1/10）</h3>
      <p>调整两个分数的<b>分子</b>与<b>分母</b>，切换长条或圆饼，直观比较分数大小！</p>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs active" id="s2fd-mode-bar" onclick="s2FdSetMode('bar')">▬ 长条图 (Bar)</button>
      <button class="btn btn-soft btn-xs" id="s2fd-mode-pie" onclick="s2FdSetMode('pie')">◔ 圆形图 (Pie)</button>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="s2FdPreset(1,2,1,4)">1/2 vs 1/4（同分子）</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdPreset(2,5,4,5)">2/5 vs 4/5（同分母）</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdPreset(1,3,1,6)">1/3 vs 1/6</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdPreset(3,8,5,8)">3/8 vs 5/8</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdPreset(1,2,5,10)">1/2 vs 5/10（等值）</button>
    </div>
    <div class="s2fd-pair">
      <div class="s2fd-box">
        <div class="s2fd-box-title" style="color:#0f766e;">分数 A（青色）</div>
        <div class="s2fd-ctrl-row">分子：<button class="s2fd-step" onclick="s2FdStep('a','n',-1)">−</button><span id="s2fd-n1">1</span><button class="s2fd-step" onclick="s2FdStep('a','n',1)">+</button></div>
        <div class="s2fd-ctrl-row">分母：<button class="s2fd-step" onclick="s2FdStep('a','d',-1)">−</button><span id="s2fd-d1">2</span><button class="s2fd-step" onclick="s2FdStep('a','d',1)">+</button></div>
      </div>
      <div class="s2fd-box">
        <div class="s2fd-box-title" style="color:#1d4ed8;">分数 B（蓝色）</div>
        <div class="s2fd-ctrl-row">分子：<button class="s2fd-step" onclick="s2FdStep('b','n',-1)">−</button><span id="s2fd-n2">1</span><button class="s2fd-step" onclick="s2FdStep('b','n',1)">+</button></div>
        <div class="s2fd-ctrl-row">分母：<button class="s2fd-step" onclick="s2FdStep('b','d',-1)">−</button><span id="s2fd-d2">4</span><button class="s2fd-step" onclick="s2FdStep('b','d',1)">+</button></div>
      </div>
    </div>
    <div class="s2fd-svg-stage" id="s2fd-stage"></div>
    <div class="s2fd-cmp-banner" id="s2fd-cmp-banner"></div>
    <div class="lab-readout" id="s2fd-cmp-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>十分格小数可视化器（0.1 – 0.9）</h3>
      <p>点击下方十分格或拖动滑块，看懂<b>小数</b>、<b>十分之几分数</b>与<b>数轴位置</b>的对应关系！</p>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="s2FdSetDecA(1)">0.1</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdSetDecA(3)">0.3</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdSetDecA(5)">0.5</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdSetDecA(7)">0.7</button>
      <button class="btn btn-soft btn-xs" onclick="s2FdSetDecA(9)">0.9</button>
    </div>
    <div class="frac-sliders">
      <label>小数 A：<b id="s2fd-deca-lbl">0.3</b> <input type="range" id="s2fd-dec-range" min="1" max="9" value="3" oninput="s2FdSetDecA(Number(this.value))"></label>
    </div>
    <div class="s2fd-dec-grid" id="s2fd-dec-grid"></div>
    <div class="lab-presets" id="s2fd-decb-row" style="align-items:center;">
      <span style="font-size:0.78rem;font-weight:800;color:var(--muted);">对比小数 B：</span>
    </div>
    <div class="s2fd-dec-bar-b" id="s2fd-dec-bar-b"></div>
    <div id="s2fd-dec-line" style="margin:6px 0;"></div>
    <div class="lab-readout" id="s2fd-dec-readout"></div>
  </section>
</div>
"""

LAB_JS_S2_FRACTIONS_DECIMALS = """
const s2FdState = { n1: 1, d1: 2, n2: 1, d2: 4, mode: 'bar', decA: 3, decB: 7 };
const s2FdDigitsZh = ['零','一','二','三','四','五','六','七','八','九','十'];

function s2FdTone(f, d) {
  if (typeof playTone === 'function') playTone(f, d || 0.06);
}
function s2FdGcd(a, b) {
  a = Math.abs(a); b = Math.abs(b);
  while (b) { const t = a % b; a = b; b = t; }
  return a || 1;
}
function s2FdZh(n, d) {
  return (s2FdDigitsZh[d] || d) + '分之' + (s2FdDigitsZh[n] || n);
}
function s2FdBarSvg(n, d, fill, tag) {
  const w = 260, h = 36, bw = 224, ox = 32, sw = bw / d;
  let cells = '';
  for (let i = 0; i < d; i++) {
    cells += `<rect x="${(ox + i * sw).toFixed(2)}" y="4" width="${sw.toFixed(2)}" height="28" fill="${i < n ? fill : '#ffffff'}" stroke="#0f172a" stroke-width="1.5"/>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" style="max-width:300px;width:100%;height:auto;">` +
    `<text x="14" y="23" font-size="13" font-weight="900" fill="${fill}" text-anchor="middle">${tag}</text>` +
    cells + `<rect x="${ox}" y="4" width="${bw}" height="28" fill="none" stroke="#0f172a" stroke-width="2.2"/></svg>`;
}
function s2FdPieSvg(n, d, fill, tag) {
  const cx = 55, cy = 55, r = 44;
  let slices = '';
  for (let i = 0; i < d; i++) {
    const a0 = -Math.PI / 2 + (2 * Math.PI * i) / d;
    const a1 = -Math.PI / 2 + (2 * Math.PI * (i + 1)) / d;
    const x0 = cx + r * Math.cos(a0), y0 = cy + r * Math.sin(a0);
    const x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
    const large = (a1 - a0) > Math.PI ? 1 : 0;
    slices += `<path d="M${cx},${cy} L${x0.toFixed(2)},${y0.toFixed(2)} A${r},${r} 0 ${large},1 ${x1.toFixed(2)},${y1.toFixed(2)} Z" fill="${i < n ? fill : '#ffffff'}" stroke="#0f172a" stroke-width="1.5"/>`;
  }
  return `<div style="text-align:center;"><div style="font-size:0.78rem;font-weight:800;color:${fill};margin-bottom:2px;">${tag}: ${n}/${d}</div>` +
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110" style="width:110px;height:110px;">${slices}` +
    `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#0f172a" stroke-width="2.2"/></svg></div>`;
}
function s2FdRenderFractions() {
  const { n1, d1, n2, d2, mode } = s2FdState;
  document.getElementById('s2fd-n1').textContent = n1;
  document.getElementById('s2fd-d1').textContent = d1;
  document.getElementById('s2fd-n2').textContent = n2;
  document.getElementById('s2fd-d2').textContent = d2;
  document.getElementById('s2fd-mode-bar').classList.toggle('active', mode === 'bar');
  document.getElementById('s2fd-mode-pie').classList.toggle('active', mode === 'pie');

  const stage = document.getElementById('s2fd-stage');
  stage.classList.toggle('is-pie', mode === 'pie');
  if (mode === 'bar') {
    stage.innerHTML = s2FdBarSvg(n1, d1, '#0d9488', 'A') + s2FdBarSvg(n2, d2, '#2563eb', 'B');
  } else {
    stage.innerHTML = s2FdPieSvg(n1, d1, '#0d9488', '分数 A') + s2FdPieSvg(n2, d2, '#2563eb', '分数 B');
  }

  const lhs = n1 * d2, rhs = n2 * d1;
  const sym = lhs > rhs ? '>' : (lhs < rhs ? '<' : '=');
  document.getElementById('s2fd-cmp-banner').innerHTML =
    `<span class="frac"><span class="fn">${n1}</span><span class="fd">${d1}</span></span>` +
    `<span class="s2fd-sym">${sym}</span>` +
    `<span class="frac"><span class="fn">${n2}</span><span class="fd">${d2}</span></span>`;

  let rule = '对比涂色部分的总长度或面积即可看出大小！';
  if (lhs === rhs) rule = '等值分数！涂色面积完全一样大。';
  else if (n1 === n2 && d1 !== d2) rule = `分子相同：分母越大，每份越小（${n1}/${d1} ${sym} ${n2}/${d2}）。`;
  else if (d1 === d2) rule = `分母相同：分子越大，分数越大（${n1}/${d1} ${sym} ${n2}/${d2}）。`;

  document.getElementById('s2fd-cmp-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">中文读法</span><span class="ro-v">${s2FdZh(n1, d1)} ${sym} ${s2FdZh(n2, d2)}</span></div>` +
    `<div class="ro-row"><span class="ro-k">比较规律</span><span class="ro-v">${rule}</span></div>`;
}
function s2FdSetMode(m) {
  s2FdState.mode = m === 'pie' ? 'pie' : 'bar';
  s2FdTone(560);
  s2FdRenderFractions();
}
function s2FdStep(which, part, delta) {
  if (which === 'a') {
    if (part === 'd') {
      s2FdState.d1 = Math.max(2, Math.min(10, s2FdState.d1 + delta));
      s2FdState.n1 = Math.max(1, Math.min(s2FdState.d1, s2FdState.n1));
    } else {
      s2FdState.n1 = Math.max(1, Math.min(s2FdState.d1, s2FdState.n1 + delta));
    }
  } else {
    if (part === 'd') {
      s2FdState.d2 = Math.max(2, Math.min(10, s2FdState.d2 + delta));
      s2FdState.n2 = Math.max(1, Math.min(s2FdState.d2, s2FdState.n2));
    } else {
      s2FdState.n2 = Math.max(1, Math.min(s2FdState.d2, s2FdState.n2 + delta));
    }
  }
  s2FdTone(520 + delta * 40);
  s2FdRenderFractions();
}
function s2FdPreset(n1, d1, n2, d2) {
  s2FdState.n1 = n1; s2FdState.d1 = d1; s2FdState.n2 = n2; s2FdState.d2 = d2;
  s2FdTone(620);
  s2FdRenderFractions();
}
function s2FdRenderDecimal() {
  const a = s2FdState.decA, b = s2FdState.decB;
  document.getElementById('s2fd-deca-lbl').textContent = '0.' + a;
  document.getElementById('s2fd-dec-range').value = a;

  let gridHtml = '';
  for (let i = 0; i < 10; i++) {
    if (i < 9) {
      gridHtml += `<button type="button" class="s2fd-dec-cell ${i < a ? 'on' : ''}" onclick="s2FdSetDecA(${i + 1})">0.1</button>`;
    } else {
      gridHtml += `<span class="s2fd-dec-cell disabled">1.0</span>`;
    }
  }
  document.getElementById('s2fd-dec-grid').innerHTML = gridHtml;

  let decBRow = '<span style="font-size:0.78rem;font-weight:800;color:var(--muted);">对比小数 B：</span>';
  for (let k = 1; k <= 9; k++) {
    decBRow += `<button type="button" class="btn btn-soft btn-xs ${k === b ? 'active' : ''}" onclick="s2FdSetDecB(${k})">0.${k}</button>`;
  }
  document.getElementById('s2fd-decb-row').innerHTML = decBRow;

  let barB = '';
  for (let i = 0; i < 10; i++) {
    barB += `<div class="s2fd-dec-cell-b ${i < b ? 'on' : ''}"></div>`;
  }
  document.getElementById('s2fd-dec-bar-b').innerHTML = barB;

  const pad = 20, span = 280, y = 26;
  let ticks = '';
  for (let k = 0; k <= 10; k++) {
    const x = pad + (k / 10) * span;
    const lbl = k === 0 ? '0' : (k === 10 ? '1' : '0.' + k);
    ticks += `<line x1="${x.toFixed(1)}" y1="${y - 6}" x2="${x.toFixed(1)}" y2="${y + 6}" stroke="#334155" stroke-width="${k === 0 || k === 10 ? 2.2 : 1.3}"/>`;
    ticks += `<text x="${x.toFixed(1)}" y="${y + 21}" font-size="9.5" font-weight="800" fill="#475569" text-anchor="middle">${lbl}</text>`;
  }
  const xa = pad + (a / 10) * span;
  const xb = pad + (b / 10) * span;
  document.getElementById('s2fd-dec-line').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 56" style="width:100%;max-width:360px;height:auto;display:block;margin:0 auto;">` +
    `<line x1="${pad}" y1="${y}" x2="${pad + span}" y2="${y}" stroke="#1e293b" stroke-width="2.2"/>` +
    ticks +
    `<circle cx="${xb.toFixed(1)}" cy="${y}" r="5" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/>` +
    `<circle cx="${xa.toFixed(1)}" cy="${y}" r="6.5" fill="#0d9488" stroke="#ffffff" stroke-width="1.8"/>` +
    `<text x="${xa.toFixed(1)}" y="12" font-size="10.5" font-weight="900" fill="#0f766e" text-anchor="middle">A: 0.${a}</text>` +
    `</svg>`;

  const g = s2FdGcd(a, 10);
  const simp = g > 1 ? ` = ${a / g}/${10 / g}` : '';
  const dSym = a > b ? '>' : (a < b ? '<' : '=');
  document.getElementById('s2fd-dec-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">小数 A</span><span class="ro-v big">0.${a}</span></div>` +
    `<div class="ro-row"><span class="ro-k">中文读法</span><span class="ro-v">零点${s2FdDigitsZh[a]}</span></div>` +
    `<div class="ro-row"><span class="ro-k">对应分数</span><span class="ro-v">${a}/10${simp}（十分之${s2FdDigitsZh[a]}）</span></div>` +
    `<div class="ro-row"><span class="ro-k">小数比较</span><span class="ro-v">0.${a} <b>${dSym}</b> 0.${b}</span></div>`;
}
function s2FdSetDecA(v) {
  s2FdState.decA = Math.max(1, Math.min(9, v));
  s2FdTone(500 + s2FdState.decA * 30);
  s2FdRenderDecimal();
}
function s2FdSetDecB(v) {
  s2FdState.decB = Math.max(1, Math.min(9, v));
  s2FdTone(480 + s2FdState.decB * 25);
  s2FdRenderDecimal();
}
function initConceptLab() {
  s2FdRenderFractions();
  s2FdRenderDecimal();
}
"""

LAB_HTML_S2_MONEY_MYR = """
<style>
.s2myr-wrap .s2myr-bank { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; }
.s2myr-wrap .s2myr-note { border: 1.8px solid; border-radius: 8px; padding: 6px 10px; font-weight: 900; font-size: 0.82rem; cursor: pointer; min-width: 66px; text-align: center; }
.s2myr-wrap .s2myr-coin { border: 2px solid; border-radius: 999px; width: 48px; height: 48px; font-weight: 900; font-size: 0.72rem; cursor: pointer; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; line-height: 1.1; }
.s2myr-wrap .s2myr-tray { min-height: 62px; padding: 10px; background: #fff; border: 1.5px dashed #94a3b8; border-radius: 12px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 10px; }
.s2myr-wrap .s2myr-chip { border: 1.5px solid; border-radius: 8px; padding: 4px 8px; font-weight: 800; font-size: 0.8rem; cursor: pointer; display: inline-flex; align-items: center; gap: 4px; }
.s2myr-wrap .s2myr-chip.is-coin { border-radius: 999px; }
.s2myr-wrap .s2myr-aba-ctrls { display: flex; flex-wrap: wrap; gap: 6px; justify-content: center; margin: 8px 0 10px; }
.s2myr-wrap .s2myr-change-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 10px; }
.s2myr-wrap .s2myr-change-stage { background: #f8fafc; border: 1.5px solid var(--line, #e2e8f0); border-radius: 12px; padding: 12px; }
.s2myr-wrap .s2myr-change-badges { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
</style>
<div class="lab-grid s2myr-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>马来西亚钱币托盘建构器（RM100 以内）</h3>
      <p>点击纸币或硬币放进托盘（点击托盘中的钱币可移走），即时换算<b>令吉与仙</b>！</p>
    </div>
    <div class="s2myr-bank">
      <button type="button" class="s2myr-note" style="background:#f3e8ff;border-color:#7e22ce;color:#581c87;" onclick="s2MyrAdd(10000)">RM 100</button>
      <button type="button" class="s2myr-note" style="background:#ccfbf1;border-color:#0f766e;color:#115e59;" onclick="s2MyrAdd(5000)">RM 50</button>
      <button type="button" class="s2myr-note" style="background:#ffedd5;border-color:#ea580c;color:#9a3412;" onclick="s2MyrAdd(2000)">RM 20</button>
      <button type="button" class="s2myr-note" style="background:#fee2e2;border-color:#dc2626;color:#991b1b;" onclick="s2MyrAdd(1000)">RM 10</button>
      <button type="button" class="s2myr-note" style="background:#dcfce7;border-color:#15803d;color:#166534;" onclick="s2MyrAdd(500)">RM 5</button>
      <button type="button" class="s2myr-note" style="background:#dbeafe;border-color:#2563eb;color:#1e3a8a;" onclick="s2MyrAdd(100)">RM 1</button>
    </div>
    <div class="s2myr-bank">
      <button type="button" class="s2myr-coin" style="background:#fef3c7;border-color:#b45309;color:#78350f;" onclick="s2MyrAdd(50)"><span>50</span><span>sen</span></button>
      <button type="button" class="s2myr-coin" style="background:#fef9c3;border-color:#ca8a04;color:#713f12;" onclick="s2MyrAdd(20)"><span>20</span><span>sen</span></button>
      <button type="button" class="s2myr-coin" style="background:#f1f5f9;border-color:#475569;color:#1e293b;" onclick="s2MyrAdd(10)"><span>10</span><span>sen</span></button>
      <button type="button" class="s2myr-coin" style="background:#e2e8f0;border-color:#64748b;color:#334155;" onclick="s2MyrAdd(5)"><span>5</span><span>sen</span></button>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPreset(1880)">RM 18.80</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPreset(3650)">RM 36.50</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPreset(7425)">RM 74.25</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPreset(10000)">RM 100.00</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrClear()">清空托盘</button>
    </div>
    <div class="s2myr-tray" id="s2myr-tray"></div>
    <div class="lab-readout" id="s2myr-tray-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>钱币算珠盘（含小数点）与令吉/仙换算器</h3>
      <p>观察算珠盘中间红色<b>小数点（•）</b>如何分开「令吉」和「仙」（1 令吉 = 100 仙）！</p>
    </div>
    <div id="s2myr-abacus" style="text-align:center;"></div>
    <div class="s2myr-aba-ctrls">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(1000)">+RM10</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(-1000)">−RM10</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(100)">+RM1</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(-100)">−RM1</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(10)">+10sen</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(-10)">−10sen</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(5)">+5sen</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrStepAba(-5)">−5sen</button>
      <button type="button" class="btn btn-primary btn-xs" onclick="s2MyrSyncAba()">同步托盘金额</button>
    </div>
    <div class="lab-readout" id="s2myr-conv-readout"></div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>小小收银员 · 找钱模拟器</h3>
      <p>挑选商品价格与付款金额，看看收银员应该找回多少<b>马来西亚纸币与硬币</b>！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrSetItem(835)">✏️ 彩色笔 RM 8.35</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrSetItem(1250)">📖 故事书 RM 12.50</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrSetItem(3460)">🏀 篮球 RM 34.60</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrSetItem(4680)">🎒 书包 RM 46.80</button>
    </div>
    <div class="s2myr-change-row">
      <label style="font-weight:800;font-size:0.86rem;">商品价格 (RM)：<input type="number" id="s2myr-price" class="q-input q-input-sm" style="width:94px;" step="0.05" min="0.05" max="100" value="12.50" oninput="s2MyrPriceInput()"></label>
      <div class="lab-presets" style="margin:0;">
        <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPay(1000)">付 RM 10</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPay(2000)">付 RM 20</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPay(5000)">付 RM 50</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2MyrPay(10000)">付 RM 100</button>
        <button type="button" class="btn btn-primary btn-xs" onclick="s2MyrPayTray()">用托盘金额支付</button>
      </div>
    </div>
    <div class="s2myr-change-stage" id="s2myr-change-stage"></div>
  </section>
</div>
"""

LAB_JS_S2_MONEY_MYR = """
const s2MyrDenoms = [10000, 5000, 2000, 1000, 500, 100, 50, 20, 10, 5];
const s2MyrStyles = {
  10000: { lbl: 'RM 100', bg: '#f3e8ff', bd: '#7e22ce', fg: '#581c87', coin: false },
  5000:  { lbl: 'RM 50',  bg: '#ccfbf1', bd: '#0f766e', fg: '#115e59', coin: false },
  2000:  { lbl: 'RM 20',  bg: '#ffedd5', bd: '#ea580c', fg: '#9a3412', coin: false },
  1000:  { lbl: 'RM 10',  bg: '#fee2e2', bd: '#dc2626', fg: '#991b1b', coin: false },
  500:   { lbl: 'RM 5',   bg: '#dcfce7', bd: '#15803d', fg: '#166534', coin: false },
  100:   { lbl: 'RM 1',   bg: '#dbeafe', bd: '#2563eb', fg: '#1e3a8a', coin: false },
  50:    { lbl: '50 sen', bg: '#fef3c7', bd: '#b45309', fg: '#78350f', coin: true },
  20:    { lbl: '20 sen', bg: '#fef9c3', bd: '#ca8a04', fg: '#713f12', coin: true },
  10:    { lbl: '10 sen', bg: '#f1f5f9', bd: '#475569', fg: '#1e293b', coin: true },
  5:     { lbl: '5 sen',  bg: '#e2e8f0', bd: '#64748b', fg: '#334155', coin: true }
};
const s2MyrState = { tray: [1000, 500, 100, 100, 100, 50, 20, 10], abaSen: 1880, priceSen: 1250, paidSen: 5000 };

function s2MyrTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2MyrFmt(sen) {
  const s = Math.max(0, Math.round(sen));
  return 'RM ' + Math.floor(s / 100) + '.' + String(s % 100).padStart(2, '0');
}
function s2MyrIntZh(n) {
  const cn = ['零','一','二','三','四','五','六','七','八','九'];
  if (n === 0) return '零';
  const h = Math.floor(n / 100), t = Math.floor((n % 100) / 10), o = n % 10;
  let out = '';
  if (h) out += cn[h] + '百';
  if (t) out += (h === 0 && t === 1 ? '' : cn[t]) + '十';
  else if (h && o) out += '零';
  if (o) out += cn[o];
  return out;
}
function s2MyrZh(sen) {
  const rm = Math.floor(sen / 100), sn = sen % 100;
  if (rm === 0 && sn === 0) return '零令吉';
  let out = '';
  if (rm > 0) out += s2MyrIntZh(rm) + '令吉';
  if (sn > 0) out += s2MyrIntZh(sn) + '仙';
  return out;
}
function s2MyrGreedy(sen) {
  let rem = Math.max(0, Math.round(sen));
  const res = [];
  for (let i = 0; i < s2MyrDenoms.length; i++) {
    const d = s2MyrDenoms[i];
    while (rem >= d) { res.push(d); rem -= d; }
  }
  return res;
}
function s2MyrTrayTotal() {
  return s2MyrState.tray.reduce((a, b) => a + b, 0);
}
function s2MyrRenderTray() {
  const trayEl = document.getElementById('s2myr-tray');
  if (!s2MyrState.tray.length) {
    trayEl.innerHTML = '<span style="color:var(--muted);font-size:0.84rem;">托盘为空，请点击上方纸币或硬币加入！</span>';
  } else {
    trayEl.innerHTML = s2MyrState.tray.map((d, idx) => {
      const st = s2MyrStyles[d];
      return `<button type="button" class="s2myr-chip ${st.coin ? 'is-coin' : ''}" style="background:${st.bg};border-color:${st.bd};color:${st.fg};" onclick="s2MyrRemove(${idx})">${st.lbl} ×</button>`;
    }).join('');
  }
  const tot = s2MyrTrayTotal();
  const warn = tot > 10000 ? ' <span style="color:#dc2626;font-size:0.8rem;">（已超过 RM 100.00）</span>' : '';
  document.getElementById('s2myr-tray-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">总金额</span><span class="ro-v big">${s2MyrFmt(tot)}${warn}</span></div>` +
    `<div class="ro-row"><span class="ro-k">中文金额</span><span class="ro-v">${s2MyrZh(tot)}</span></div>` +
    `<div class="ro-row"><span class="ro-k">换算为仙</span><span class="ro-v">${tot} sen</span></div>`;
}
function s2MyrAdd(val) {
  if (s2MyrTrayTotal() + val > 20000) return;
  s2MyrState.tray.push(val);
  s2MyrState.abaSen = s2MyrTrayTotal();
  s2MyrTone(560);
  s2MyrRenderTray();
  s2MyrRenderAbacus();
}
function s2MyrRemove(idx) {
  s2MyrState.tray.splice(idx, 1);
  s2MyrState.abaSen = s2MyrTrayTotal();
  s2MyrTone(420);
  s2MyrRenderTray();
  s2MyrRenderAbacus();
}
function s2MyrClear() {
  s2MyrState.tray = [];
  s2MyrState.abaSen = 0;
  s2MyrTone(380);
  s2MyrRenderTray();
  s2MyrRenderAbacus();
}
function s2MyrPreset(sen) {
  s2MyrState.tray = s2MyrGreedy(sen);
  s2MyrState.abaSen = sen;
  s2MyrTone(600);
  s2MyrRenderTray();
  s2MyrRenderAbacus();
}
function s2MyrRenderAbacus() {
  const sen = Math.max(0, Math.min(99995, s2MyrState.abaSen));
  const use5 = sen >= 10000;
  const cols = use5 ? 5 : 4;
  const labels = use5 ? ['百令吉','十令吉','一令吉','十仙','一仙'] : ['十令吉','一令吉','十仙','一仙'];
  const sStr = String(sen).padStart(cols, '0');
  const digs = sStr.split('').map(Number);

  const rodW = 44, padX = 28;
  const w = padX * 2 + (cols - 1) * rodW;
  const topY = 20, beamY = 54, botY = 134, h = 148;
  const splitIdx = cols - 2;
  const dotX = padX + (splitIdx - 0.5) * rodW;

  let els = `<rect x="6" y="${topY}" width="${w - 12}" height="${botY - topY}" rx="8" fill="#fdfbf7" stroke="#334155" stroke-width="2.4"/>`;
  els += `<line x1="${dotX.toFixed(1)}" y1="${topY + 3}" x2="${dotX.toFixed(1)}" y2="${botY - 3}" stroke="#ef4444" stroke-width="1.4" stroke-dasharray="3,3" opacity="0.6"/>`;
  els += `<rect x="8" y="${beamY - 3}" width="${w - 16}" height="6" fill="#334155"/>`;

  digs.forEach((val, i) => {
    const cx = padX + i * rodW;
    els += `<line x1="${cx}" y1="${topY + 2}" x2="${cx}" y2="${botY - 2}" stroke="#94a3b8" stroke-width="2"/>`;
    els += `<text x="${cx}" y="${topY - 5}" font-size="10" font-weight="800" fill="#475569" text-anchor="middle">${labels[i]}</text>`;
    const up = val >= 5, lo = val % 5;
    const uy = up ? beamY - 10 : topY + 11;
    els += `<ellipse cx="${cx}" cy="${uy}" rx="11" ry="6.5" fill="${up ? '#0f172a' : '#ffffff'}" stroke="#0f172a" stroke-width="1.6"/>`;
    for (let b = 0; b < 4; b++) {
      const on = b < lo;
      const ly = on ? (beamY + 11 + b * 14) : (botY - 10 - (3 - b) * 14);
      els += `<ellipse cx="${cx}" cy="${ly}" rx="11" ry="6.5" fill="${on ? '#0f172a' : '#ffffff'}" stroke="#0f172a" stroke-width="1.6"/>`;
    }
  });
  els += `<circle cx="${dotX.toFixed(1)}" cy="${beamY}" r="5.5" fill="#ffffff" stroke="#dc2626" stroke-width="1.8"/>`;
  els += `<circle cx="${dotX.toFixed(1)}" cy="${beamY}" r="2.8" fill="#dc2626"/>`;

  document.getElementById('s2myr-abacus').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" style="max-width:260px;width:100%;height:auto;display:block;margin:0 auto;">${els}</svg>`;

  const rm = Math.floor(sen / 100), sn = sen % 100;
  document.getElementById('s2myr-conv-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">换算规则</span><span class="ro-v">1 令吉 = 100 仙</span></div>` +
    `<div class="ro-row"><span class="ro-k">算珠盘读数</span><span class="ro-v big">${s2MyrFmt(sen)}</span></div>` +
    `<div class="ro-row"><span class="ro-k">令吉与仙</span><span class="ro-v">${rm} 令吉 ${sn} 仙 = ${sen} sen</span></div>`;
}
function s2MyrStepAba(delta) {
  s2MyrState.abaSen = Math.max(0, Math.min(20000, s2MyrState.abaSen + delta));
  s2MyrTone(520);
  s2MyrRenderAbacus();
}
function s2MyrSyncAba() {
  s2MyrState.abaSen = s2MyrTrayTotal();
  s2MyrTone(640);
  s2MyrRenderAbacus();
}
function s2MyrRenderChange() {
  const { priceSen, paidSen } = s2MyrState;
  const stage = document.getElementById('s2myr-change-stage');
  if (paidSen < priceSen) {
    const diff = priceSen - paidSen;
    stage.innerHTML = `<div style="font-weight:900;color:#dc2626;">不够钱哦！付款 ${s2MyrFmt(paidSen)} 少于商品价格 ${s2MyrFmt(priceSen)}，还差 <b>${s2MyrFmt(diff)}</b>。</div>`;
    return;
  }
  if (paidSen === priceSen) {
    stage.innerHTML = `<div style="font-weight:900;color:#059669;">刚刚好！付款 ${s2MyrFmt(paidSen)} = 商品价格 ${s2MyrFmt(priceSen)}，无需找钱（RM 0.00）✓</div>`;
    return;
  }
  const changeSen = paidSen - priceSen;
  const coins = s2MyrGreedy(changeSen);
  const badges = coins.map(d => {
    const st = s2MyrStyles[d];
    return `<span class="s2myr-chip ${st.coin ? 'is-coin' : ''}" style="background:${st.bg};border-color:${st.bd};color:${st.fg};cursor:default;">${st.lbl}</span>`;
  }).join('');
  stage.innerHTML =
    `<div style="font-size:1.05rem;font-weight:900;color:var(--accent-dark,#0f766e);">${s2MyrFmt(paidSen)} − ${s2MyrFmt(priceSen)} = <span style="color:#dc2626;">${s2MyrFmt(changeSen)}</span>（${s2MyrZh(changeSen)}）</div>` +
    `<div style="font-size:0.82rem;color:var(--muted);margin-top:4px;">找回钱币组合（共 ${coins.length} 张/枚）：</div>` +
    `<div class="s2myr-change-badges">${badges}</div>`;
}
function s2MyrSetItem(sen) {
  s2MyrState.priceSen = sen;
  document.getElementById('s2myr-price').value = (sen / 100).toFixed(2);
  s2MyrTone(560);
  s2MyrRenderChange();
}
function s2MyrPriceInput() {
  const v = parseFloat(document.getElementById('s2myr-price').value || '0');
  s2MyrState.priceSen = Math.max(0, Math.min(20000, Math.round(v * 100 / 5) * 5));
  s2MyrRenderChange();
}
function s2MyrPay(sen) {
  s2MyrState.paidSen = sen;
  s2MyrTone(620);
  s2MyrRenderChange();
}
function s2MyrPayTray() {
  s2MyrState.paidSen = s2MyrTrayTotal();
  s2MyrTone(650);
  s2MyrRenderChange();
}
function initConceptLab() {
  s2MyrRenderTray();
  s2MyrRenderAbacus();
  s2MyrRenderChange();
}
"""

LAB_HTML_S2_TIME_CLOCK = """
<style>
.s2clk-wrap .s2clk-stage { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.s2clk-wrap .s2clk-digital { font-family: monospace; font-size: 1.75rem; font-weight: 900; letter-spacing: 2px; background: #0f172a; color: #5eead4; padding: 6px 18px; border-radius: 12px; }
.s2clk-wrap .s2clk-step-row { display: flex; flex-wrap: wrap; gap: 6px; justify-content: center; margin: 4px 0; }
.s2clk-wrap .s2clk-min5-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; margin: 10px 0; }
.s2clk-wrap .s2clk-m5-btn { border: 1.5px solid #cbd5e1; background: #fff; border-radius: 10px; padding: 8px 4px; font-weight: 800; font-size: 0.8rem; cursor: pointer; text-align: center; }
.s2clk-wrap .s2clk-m5-btn.active { background: var(--accent, #0d9488); color: #fff; border-color: var(--accent, #0d9488); }
.s2clk-wrap .s2clk-unit-grid { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0; }
@media (max-width: 680px) { .s2clk-wrap .s2clk-min5-grid { grid-template-columns: repeat(3, 1fr); } }
</style>
<div class="lab-grid s2clk-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>互动时钟（模拟 ↔ 数字 ↔ 中文时刻）</h3>
      <p>拨动时针与分针，同时观察<b>阴影扇形（一刻/半/三刻）</b>、数字时钟与中文读法！</p>
    </div>
    <div class="s2clk-stage">
      <div id="s2clk-svg-wrap"></div>
      <div class="s2clk-digital" id="s2clk-digital">03:15</div>
      <div class="s2clk-step-row">
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(-1,0)">−1 时</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(1,0)">+1 时</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(0,-5)">−5 分</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(0,5)">+5 分</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(0,-1)">−1 分</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkStep(0,1)">+1 分</button>
      </div>
      <div class="lab-presets" style="justify-content:center;">
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(3,0)">3:00 (正)</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(3,15)">3:15 (一刻)</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(3,30)">3:30 (半)</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(3,45)">3:45 (三刻)</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(7,25)">7:25</button>
        <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkSet(11,55)">11:55</button>
        <button type="button" class="btn btn-soft btn-xs active" id="s2clk-outer-btn" onclick="s2ClkToggleOuter()">显示外圈 5 分钟刻度</button>
      </div>
    </div>
    <div class="lab-readout" id="s2clk-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>分针「5 分一格」探索器与时间换算</h3>
      <p>分针每走 1 大格就是 <b>5 分钟</b>！点击钟面数字 1–12，用 5 的乘法表立刻算出分钟！</p>
    </div>
    <div class="s2clk-min5-grid" id="s2clk-min5-grid"></div>
    <div class="lab-readout" id="s2clk-min5-readout" style="margin-bottom:12px;"></div>
    <div style="font-size:0.84rem;font-weight:900;color:var(--ink);margin-bottom:6px;">⏱️ 二年级核心时间单位换算：</div>
    <div class="s2clk-unit-grid">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkUnitDemo(0)">1 小时 = 60 分钟</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkUnitDemo(1)">半小时 = 30 分钟</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkUnitDemo(2)">一刻钟 = 15 分钟</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkUnitDemo(3)">三刻钟 = 45 分钟</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2ClkUnitDemo(4)">1 天 = 24 小时</button>
    </div>
    <div class="lab-readout" id="s2clk-unit-readout"></div>
  </section>
</div>
"""

LAB_JS_S2_TIME_CLOCK = """
const s2ClkState = { h: 3, m: 15, showMinLabels: true, activeK: 3 };
const s2ClkZhNums = ['零','一','二','三','四','五','六','七','八','九','十','十一','十二'];

function s2ClkTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2ClkMinZh(m) {
  if (m === 0) return '正';
  const d = ['零','一','二','三','四','五','六','七','八','九'];
  if (m < 10) return '零' + d[m] + '分';
  const t = Math.floor(m / 10), o = m % 10;
  return (t === 1 ? '十' : d[t] + '十') + (o ? d[o] : '') + '分';
}
function s2ClkSpecialZh(h, m) {
  const hz = s2ClkZhNums[h];
  if (m === 0) return hz + '时正';
  if (m === 15) return hz + '时一刻';
  if (m === 30) return hz + '时半';
  if (m === 45) return hz + '时三刻';
  return hz + '时' + s2ClkMinZh(m);
}
function s2ClkPt(cx, cy, r, deg) {
  const rad = (deg - 90) * Math.PI / 180;
  return [cx + r * Math.cos(rad), cy + r * Math.sin(rad)];
}
function s2ClkRender() {
  const { h, m, showMinLabels } = s2ClkState;
  const cx = 120, cy = 120, R = showMinLabels ? 86 : 98;
  const hourDeg = ((h % 12) * 30) + m * 0.5;
  const minDeg = m * 6;

  let els = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#ffffff" stroke="#334155" stroke-width="3.2"/>`;
  if (m > 0) {
    const [sx, sy] = s2ClkPt(cx, cy, R - 4, 0);
    const [ex, ey] = s2ClkPt(cx, cy, R - 4, minDeg);
    const large = minDeg > 180 ? 1 : 0;
    els += `<path d="M${cx},${cy} L${sx.toFixed(1)},${sy.toFixed(1)} A${R - 4},${R - 4} 0 ${large},1 ${ex.toFixed(1)},${ey.toFixed(1)} Z" fill="#0d9488" fill-opacity="0.16"/>`;
  }
  for (let k = 0; k < 60; k++) {
    const deg = k * 6;
    const isMaj = k % 5 === 0;
    const [x1, y1] = s2ClkPt(cx, cy, isMaj ? R - 11 : R - 6.5, deg);
    const [x2, y2] = s2ClkPt(cx, cy, R - 2.5, deg);
    els += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${isMaj ? '#0f172a' : '#94a3b8'}" stroke-width="${isMaj ? 2.2 : 1.1}"/>`;
  }
  for (let hr = 1; hr <= 12; hr++) {
    const [nx, ny] = s2ClkPt(cx, cy, R - 21, hr * 30);
    els += `<text x="${nx.toFixed(1)}" y="${(ny + 5).toFixed(1)}" font-size="14" font-weight="800" fill="#0f172a" text-anchor="middle">${hr}</text>`;
  }
  if (showMinLabels) {
    for (let k = 1; k <= 12; k++) {
      const mm = k * 5;
      const [ox, oy] = s2ClkPt(cx, cy, R + 14, k * 30);
      els += `<text x="${ox.toFixed(1)}" y="${(oy + 4).toFixed(1)}" font-size="10.5" font-weight="800" fill="#0f766e" text-anchor="middle">${String(mm).padStart(2, '0')}</text>`;
    }
  }
  const [hx0, hy0] = s2ClkPt(cx, cy, -10, hourDeg);
  const [hx1, hy1] = s2ClkPt(cx, cy, R * 0.52, hourDeg);
  const [mx0, my0] = s2ClkPt(cx, cy, -12, minDeg);
  const [mx1, my1] = s2ClkPt(cx, cy, R * 0.78, minDeg);
  els += `<line x1="${hx0.toFixed(1)}" y1="${hy0.toFixed(1)}" x2="${hx1.toFixed(1)}" y2="${hy1.toFixed(1)}" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/>`;
  els += `<line x1="${mx0.toFixed(1)}" y1="${my0.toFixed(1)}" x2="${mx1.toFixed(1)}" y2="${my1.toFixed(1)}" stroke="#0d9488" stroke-width="3.2" stroke-linecap="round"/>`;
  els += `<circle cx="${cx}" cy="${cy}" r="5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>`;

  document.getElementById('s2clk-svg-wrap').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" style="width:210px;max-width:100%;height:auto;display:block;">${els}</svg>`;
  document.getElementById('s2clk-digital').textContent = String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0');
  document.getElementById('s2clk-outer-btn').classList.toggle('active', showMinLabels);

  const nextH = (h % 12) + 1;
  const hPos = m === 0 ? `时针正指 ${h}` : `时针在 ${h} 与 ${nextH} 之间`;
  const mPos = m % 5 === 0
    ? `分针指向数字 ${m === 0 ? 12 : m / 5} → ${m === 0 ? '整点 (0 分)' : (m / 5) + ' × 5 = ' + m + ' 分'}`
    : `分针走过 ${m} 小格 = ${m} 分`;

  document.getElementById('s2clk-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">标准读法</span><span class="ro-v">${s2ClkZhNums[h]}时${s2ClkMinZh(m)}</span></div>` +
    `<div class="ro-row"><span class="ro-k">常用说法</span><span class="ro-v big">${s2ClkSpecialZh(h, m)}</span></div>` +
    `<div class="ro-row"><span class="ro-k">指针提示</span><span class="ro-v">${hPos} · ${mPos}</span></div>`;

  let m5 = '';
  for (let k = 1; k <= 12; k++) {
    const isAct = (m === 0 && k === 12) || (m === k * 5);
    m5 += `<button type="button" class="s2clk-m5-btn ${isAct ? 'active' : ''}" onclick="s2ClkPick5(${k})">数字 ${k}<br><small>${k * 5} 分</small></button>`;
  }
  document.getElementById('s2clk-min5-grid').innerHTML = m5;
  const kShow = m === 0 ? 12 : Math.max(1, Math.floor(m / 5));
  document.getElementById('s2clk-min5-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">乘法口诀</span><span class="ro-v big">数字 ${kShow} × 5 = ${kShow * 5} 分钟${kShow === 12 ? '（= 1 小时 / 整点）' : ''}</span></div>`;
}
function s2ClkSet(h, m) {
  s2ClkState.h = ((h - 1) % 12 + 12) % 12 + 1;
  s2ClkState.m = ((m % 60) + 60) % 60;
  s2ClkTone(580);
  s2ClkRender();
}
function s2ClkStep(dh, dm) {
  let total = (s2ClkState.h % 12) * 60 + s2ClkState.m + dh * 60 + dm;
  total = ((total % 720) + 720) % 720;
  const nh = Math.floor(total / 60);
  s2ClkState.h = nh === 0 ? 12 : nh;
  s2ClkState.m = total % 60;
  s2ClkTone(520);
  s2ClkRender();
}
function s2ClkPick5(k) {
  s2ClkState.activeK = k;
  s2ClkState.m = (k * 5) % 60;
  s2ClkTone(500 + k * 25);
  s2ClkRender();
}
function s2ClkToggleOuter() {
  s2ClkState.showMinLabels = !s2ClkState.showMinLabels;
  s2ClkTone(540);
  s2ClkRender();
}
function s2ClkUnitDemo(idx) {
  const demos = [
    { m: 0, txt: '分针转完完整一圈（12 大格 × 5 分）= <b>60 分钟 = 1 小时</b>！' },
    { m: 30, txt: '分针转半圈（指向 6）= <b>30 分钟 = 半小时</b>（三时半）！' },
    { m: 15, txt: '分针转 1/4 圈（指向 3）= <b>15 分钟 = 一刻钟</b>（三时一刻）！' },
    { m: 45, txt: '分针转 3/4 圈（指向 9）= <b>45 分钟 = 三刻钟</b>（三时三刻）！' },
    { m: null, txt: '时针在钟面上转完 <b>2 圈</b>（12 + 12）= <b>24 小时 = 1 天</b>！' }
  ];
  const d = demos[idx] || demos[0];
  if (d.m !== null) { s2ClkState.m = d.m; s2ClkRender(); }
  s2ClkTone(620);
  document.getElementById('s2clk-unit-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">概念解析</span><span class="ro-v">${d.txt}</span></div>`;
}
function initConceptLab() {
  s2ClkRender();
  s2ClkUnitDemo(0);
}
"""

LAB_HTML_S2_MEASUREMENT = """
<style>
.s2meas-wrap .s2meas-svg-box { text-align: center; margin: 8px 0; }
.s2meas-wrap .s2meas-svg-box svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
</style>
<div class="lab-grid s2meas-wrap">
  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>厘米（cm）与米（m）互动直尺</h3>
      <p>拖动滑块移动物体起点与长度，特别练习<b>「非零起点」的减法读数技巧</b>（终点 − 起点）！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasRulerPreset(0,8,'铅笔')">✏️ 铅笔（0→8 cm）</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasRulerPreset(2,7,'蜡笔')">🖍️ 蜡笔（2→9 cm，非零起点！）</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasRulerPreset(4,4,'回形针')">📎 回形针（4→8 cm）</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasRulerPreset(0,15,'整尺')">📏 整尺（0→15 cm）</button>
    </div>
    <div class="frac-sliders">
      <label>物体起点：<b id="s2meas-rstart-val">2</b> cm <input type="range" id="s2meas-rstart" min="0" max="10" value="2" oninput="s2MeasUpdateRuler()"></label>
      <label>物体长度：<b id="s2meas-rlen-val">7</b> cm <input type="range" id="s2meas-rlen" min="1" max="15" value="7" oninput="s2MeasUpdateRuler()"></label>
    </div>
    <div class="s2meas-svg-box" id="s2meas-ruler-svg"></div>
    <div class="lab-readout" id="s2meas-ruler-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>克（g）与公斤（kg）互动台秤</h3>
      <p>切换<b>克秤（0–1000 g）</b>或<b>公斤秤（0–5 kg）</b>，观察指针刻度与质量换算！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs active" id="s2meas-sc-g" onclick="s2MeasSetScaleMode('g')">克秤 (0–1000 g)</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2meas-sc-kg" onclick="s2MeasSetScaleMode('kg')">公斤秤 (0–5 kg)</button>
    </div>
    <div class="lab-presets" id="s2meas-sc-presets"></div>
    <div class="frac-sliders">
      <label>质量读数：<b id="s2meas-sc-val">450 g</b> <input type="range" id="s2meas-scale-range" min="0" max="1000" step="50" value="450" oninput="s2MeasScaleSlide(Number(this.value))"></label>
    </div>
    <div class="s2meas-svg-box" id="s2meas-scale-svg"></div>
    <div class="lab-readout" id="s2meas-scale-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>毫升（ml）与升（l）互动量筒</h3>
      <p>倒水观察液面弯月面与<b>平视刻度线</b>，记住 <b>1000 ml = 1 l</b>！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasPour(50)">+50 ml</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasPour(100)">+100 ml</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasPour(250)">+250 ml</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasSetCyl(1000)">倒满 1 l</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2MeasSetCyl(0)">倒空</button>
    </div>
    <div class="frac-sliders">
      <label>液体体积：<b id="s2meas-cyl-val">550 ml</b> <input type="range" id="s2meas-cyl-range" min="0" max="1000" step="50" value="550" oninput="s2MeasSetCyl(Number(this.value))"></label>
    </div>
    <div class="s2meas-svg-box" id="s2meas-cyl-svg"></div>
    <div class="lab-readout" id="s2meas-cyl-readout"></div>
  </section>
</div>
"""

LAB_JS_S2_MEASUREMENT = """
const s2MeasState = { rStart: 2, rLen: 7, rObj: '蜡笔', scaleMode: 'g', scaleVal: 450, cylMl: 550 };

function s2MeasTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2MeasPolar(cx, cy, r, deg) {
  const rad = (deg - 90) * Math.PI / 180;
  return [cx + r * Math.cos(rad), cy + r * Math.sin(rad)];
}
function s2MeasRenderRuler() {
  const s = s2MeasState.rStart;
  const maxLen = 15 - s;
  if (s2MeasState.rLen > maxLen) s2MeasState.rLen = maxLen;
  const len = s2MeasState.rLen;
  const end = s + len;

  document.getElementById('s2meas-rstart').value = s;
  document.getElementById('s2meas-rlen').max = maxLen;
  document.getElementById('s2meas-rlen').value = len;
  document.getElementById('s2meas-rstart-val').textContent = s;
  document.getElementById('s2meas-rlen-val').textContent = len;

  const w = 540, padL = 24, span = 492, rulerY = 58;
  const xOf = cm => padL + (cm / 15) * span;
  const x0 = xOf(s), x1 = xOf(end);
  let els = '';
  els += `<line x1="${x0.toFixed(1)}" y1="40" x2="${x0.toFixed(1)}" y2="${rulerY}" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="3,2"/>`;
  els += `<line x1="${x1.toFixed(1)}" y1="40" x2="${x1.toFixed(1)}" y2="${rulerY}" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="3,2"/>`;
  els += `<rect x="${x0.toFixed(1)}" y="22" width="${Math.max(8, x1 - x0).toFixed(1)}" height="18" rx="5" fill="#0d9488" fill-opacity="0.88" stroke="#0f172a" stroke-width="1.4"/>`;
  els += `<text x="${((x0 + x1) / 2).toFixed(1)}" y="16" font-size="12" font-weight="900" fill="#0f172a" text-anchor="middle">${s2MeasState.rObj}（${len} cm）</text>`;
  els += `<rect x="10" y="${rulerY}" width="${w - 20}" height="52" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>`;

  for (let c = 0; c <= 15; c++) {
    const tx = xOf(c);
    els += `<line x1="${tx.toFixed(1)}" y1="${rulerY}" x2="${tx.toFixed(1)}" y2="${rulerY + 18}" stroke="#0f172a" stroke-width="1.8"/>`;
    els += `<text x="${tx.toFixed(1)}" y="${rulerY + 36}" font-size="12" font-weight="800" fill="#0f172a" text-anchor="middle">${c}</text>`;
    if (c < 15) {
      for (let mm = 1; mm < 10; mm++) {
        const mx = xOf(c + mm * 0.1);
        const hTick = mm === 5 ? 12 : 7;
        els += `<line x1="${mx.toFixed(1)}" y1="${rulerY}" x2="${mx.toFixed(1)}" y2="${rulerY + hTick}" stroke="${mm === 5 ? '#334155' : '#64748b'}" stroke-width="${mm === 5 ? 1.2 : 0.8}"/>`;
      }
    }
  }
  els += `<text x="${w - 16}" y="${rulerY + 47}" font-size="10.5" font-weight="900" fill="#92400e" text-anchor="end">cm</text>`;

  document.getElementById('s2meas-ruler-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} 125" style="max-width:540px;">${els}</svg>`;

  const calc = s === 0
    ? `直接读取终点：<b>${len} cm</b>`
    : `非零起点计算：终点 ${end} cm − 起点 ${s} cm = <b>${len} cm</b>`;
  document.getElementById('s2meas-ruler-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">长度读数</span><span class="ro-v big">${calc}</span></div>` +
    `<div class="ro-row"><span class="ro-k">单位换算</span><span class="ro-v">1 m = 100 cm（当前 ${len} cm，比 1 m 短 ${100 - len} cm）</span></div>`;
}
function s2MeasUpdateRuler() {
  s2MeasState.rStart = Number(document.getElementById('s2meas-rstart').value);
  s2MeasState.rLen = Number(document.getElementById('s2meas-rlen').value);
  s2MeasRenderRuler();
}
function s2MeasRulerPreset(s, l, name) {
  s2MeasState.rStart = s; s2MeasState.rLen = l; s2MeasState.rObj = name;
  s2MeasTone(580);
  s2MeasRenderRuler();
}
function s2MeasRenderScale() {
  const isG = s2MeasState.scaleMode === 'g';
  const maxVal = isG ? 1000 : 5;
  const val = s2MeasState.scaleVal;
  const step = isG ? 100 : 1;
  const unit = isG ? 'g' : 'kg';

  document.getElementById('s2meas-sc-g').classList.toggle('active', isG);
  document.getElementById('s2meas-sc-kg').classList.toggle('active', !isG);
  const rng = document.getElementById('s2meas-scale-range');
  rng.max = maxVal;
  rng.step = isG ? 50 : 0.5;
  rng.value = val;
  document.getElementById('s2meas-sc-val').textContent = val + ' ' + unit;

  const presets = isG
    ? [[200,'200 g'],[500,'500 g'],[750,'750 g'],[1000,'1000 g = 1 kg']]
    : [[1,'1 kg'],[2.5,'2.5 kg'],[4,'4 kg'],[5,'5 kg']];
  document.getElementById('s2meas-sc-presets').innerHTML = presets.map(p =>
    `<button type="button" class="btn btn-soft btn-xs" onclick="s2MeasScaleSlide(${p[0]})">${p[1]}</button>`
  ).join('');

  const cx = 110, cy = 132, R = 64;
  let els = `<path d="M46,24 L174,24 L162,38 L58,38 Z" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>`;
  els += `<rect x="102" y="38" width="16" height="14" fill="#94a3b8" stroke="#334155" stroke-width="1.5"/>`;
  els += `<rect x="34" y="52" width="152" height="156" rx="18" fill="#f1f5f9" stroke="#334155" stroke-width="2.2"/>`;
  els += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#ffffff" stroke="#334155" stroke-width="2.4"/>`;

  const nMaj = Math.round(maxVal / step);
  for (let k = 0; k < nMaj; k++) {
    const v = k * step;
    const deg = (v / maxVal) * 360;
    const [x1, y1] = s2MeasPolar(cx, cy, R - 11, deg);
    const [x2, y2] = s2MeasPolar(cx, cy, R - 2, deg);
    const [lx, ly] = s2MeasPolar(cx, cy, R - 21, deg);
    els += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#0f172a" stroke-width="2"/>`;
    els += `<text x="${lx.toFixed(1)}" y="${(ly + 3.5).toFixed(1)}" font-size="10" font-weight="800" fill="#0f172a" text-anchor="middle">${v}</text>`;
    const [mx1, my1] = s2MeasPolar(cx, cy, R - 7, deg + 180 / nMaj);
    const [mx2, my2] = s2MeasPolar(cx, cy, R - 2, deg + 180 / nMaj);
    els += `<line x1="${mx1.toFixed(1)}" y1="${my1.toFixed(1)}" x2="${mx2.toFixed(1)}" y2="${my2.toFixed(1)}" stroke="#64748b" stroke-width="1.2"/>`;
  }
  els += `<text x="${cx}" y="${cy + 26}" font-size="12" font-weight="900" fill="#0f766e" text-anchor="middle">${unit}</text>`;

  const nd = (val / maxVal) * 360;
  const [tx, ty] = s2MeasPolar(cx, cy, R - 12, nd);
  const [slx, sly] = s2MeasPolar(cx, cy, 3.5, nd - 90);
  const [srx, sry] = s2MeasPolar(cx, cy, 3.5, nd + 90);
  const [tlx, tly] = s2MeasPolar(cx, cy, -12, nd);
  els += `<polygon points="${tx.toFixed(1)},${ty.toFixed(1)} ${srx.toFixed(1)},${sry.toFixed(1)} ${tlx.toFixed(1)},${tly.toFixed(1)} ${slx.toFixed(1)},${sly.toFixed(1)}" fill="#dc2626"/>`;
  els += `<circle cx="${cx}" cy="${cy}" r="5" fill="#1e293b" stroke="#ffffff" stroke-width="1.5"/>`;

  document.getElementById('s2meas-scale-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220" style="width:200px;">${els}</svg>`;

  const eq = isG
    ? (val === 1000 ? '1000 g = 1 kg' : (val === 500 ? '500 g = 半公斤 (0.5 kg)' : '1000 g = 1 kg，每大格代表 100 g'))
    : `${val} kg = ${Math.round(val * 1000)} g（每大格代表 1 kg）`;
  document.getElementById('s2meas-scale-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">台秤读数</span><span class="ro-v big">${val} ${unit}</span></div>` +
    `<div class="ro-row"><span class="ro-k">质量换算</span><span class="ro-v">${eq}</span></div>`;
}
function s2MeasSetScaleMode(mode) {
  s2MeasState.scaleMode = mode === 'kg' ? 'kg' : 'g';
  s2MeasState.scaleVal = s2MeasState.scaleMode === 'g' ? 450 : 2.5;
  s2MeasTone(560);
  s2MeasRenderScale();
}
function s2MeasScaleSlide(v) {
  s2MeasState.scaleVal = v;
  s2MeasRenderScale();
}
function s2MeasRenderCyl() {
  const ml = Math.max(0, Math.min(1000, s2MeasState.cylMl));
  document.getElementById('s2meas-cyl-range').value = ml;
  document.getElementById('s2meas-cyl-val').textContent = ml + ' ml';

  const xL = 74, cw = 68, xR = xL + cw, cx = xL + cw / 2;
  const yTop = 22, yMax = 42, yZero = 192, yBase = 202;
  const yOf = v => yZero - (v / 1000) * (yZero - yMax);

  let els = `<rect x="${xL}" y="${yTop}" width="${cw}" height="${yBase - yTop}" fill="#f8fafc"/>`;
  if (ml > 0) {
    const yl = yOf(ml);
    els += `<rect x="${xL + 2}" y="${yl.toFixed(1)}" width="${cw - 4}" height="${Math.max(1, yBase - 4 - yl).toFixed(1)}" fill="#60a5fa" fill-opacity="0.72"/>`;
    els += `<ellipse cx="${cx}" cy="${yl.toFixed(1)}" rx="${cw / 2 - 2}" ry="4.5" fill="#bfdbfe" stroke="#2563eb" stroke-width="1.5"/>`;
    els += `<line x1="12" y1="${yl.toFixed(1)}" x2="${xL - 4}" y2="${yl.toFixed(1)}" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4,2"/>`;
    els += `<text x="12" y="${(yl - 5).toFixed(1)}" font-size="9.5" font-weight="800" fill="#dc2626">👁️ 平视</text>`;
  }
  for (let v = 100; v <= 1000; v += 100) {
    const yt = yOf(v);
    els += `<line x1="${xR - 16}" y1="${yt.toFixed(1)}" x2="${xR}" y2="${yt.toFixed(1)}" stroke="#0f172a" stroke-width="1.5"/>`;
    els += `<text x="${xR + 6}" y="${(yt + 3.5).toFixed(1)}" font-size="10" font-weight="700" fill="#0f172a">${v}</text>`;
    const ym = yOf(v - 50);
    els += `<line x1="${xR - 9}" y1="${ym.toFixed(1)}" x2="${xR}" y2="${ym.toFixed(1)}" stroke="#64748b" stroke-width="1"/>`;
  }
  els += `<text x="${xR + 6}" y="${yTop + 6}" font-size="11" font-weight="900" fill="#0f766e">ml</text>`;
  els += `<path d="M${xL},${yTop} L${xL},${yBase} L${xR},${yBase} L${xR},${yTop}" fill="none" stroke="#334155" stroke-width="2.2"/>`;
  els += `<ellipse cx="${cx}" cy="${yTop}" rx="${cw / 2}" ry="5.5" fill="#ffffff" fill-opacity="0.35" stroke="#334155" stroke-width="2"/>`;
  els += `<rect x="${xL - 12}" y="${yBase}" width="${cw + 24}" height="8" rx="4" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>`;

  document.getElementById('s2meas-cyl-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220" style="width:200px;">${els}</svg>`;

  const eq = ml === 1000 ? '1000 ml = 1 l（刚好 1 升！）' : (ml === 500 ? '500 ml = 半升 (0.5 l)' : '1000 ml = 1 l，平视弯月面最低处读数');
  document.getElementById('s2meas-cyl-readout').innerHTML =
    `<div class="ro-row"><span class="ro-k">量筒读数</span><span class="ro-v big">${ml} ml</span></div>` +
    `<div class="ro-row"><span class="ro-k">体积换算</span><span class="ro-v">${eq}</span></div>`;
}
function s2MeasPour(delta) {
  s2MeasState.cylMl = Math.max(0, Math.min(1000, s2MeasState.cylMl + delta));
  s2MeasTone(600);
  s2MeasRenderCyl();
}
function s2MeasSetCyl(v) {
  s2MeasState.cylMl = Math.max(0, Math.min(1000, v));
  s2MeasTone(540);
  s2MeasRenderCyl();
}
function initConceptLab() {
  s2MeasRenderRuler();
  s2MeasRenderScale();
  s2MeasRenderCyl();
}
"""

LAB_HTML_S2_SPACE_3D = """
<style>
.s2sp-wrap .s2sp-stage { background: #f8fafc; border: 1.5px solid var(--line, #e2e8f0); border-radius: 12px; padding: 8px; text-align: center; margin-bottom: 10px; }
.s2sp-wrap .s2sp-stage svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
.s2sp-wrap .s2sp-idcard { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-bottom: 10px; }
.s2sp-wrap .s2sp-stat { border: 1.5px solid #cbd5e1; background: #fff; border-radius: 10px; padding: 6px 4px; text-align: center; cursor: pointer; }
.s2sp-wrap .s2sp-stat.active { border-width: 2px; background: #f0fdfa; }
.s2sp-wrap .s2sp-stat-k { font-size: 0.72rem; font-weight: 800; color: var(--muted, #556575); }
.s2sp-wrap .s2sp-stat-v { font-size: 1.15rem; font-weight: 900; }
.s2sp-wrap .s2sp-note { font-size: 0.82rem; font-weight: 800; padding: 6px 10px; border-radius: 9px; background: #fffbeb; border: 1.5px solid #fcd34d; color: #92400e; margin-bottom: 8px; }
.s2sp-wrap .s2sp-net-face { cursor: pointer; transition: opacity 0.15s; }
.s2sp-wrap .s2sp-net-face:hover { opacity: 0.85; }
@media (max-width: 680px) { .s2sp-wrap .s2sp-idcard { grid-template-columns: repeat(3, 1fr); } }
</style>
<div class="lab-grid s2sp-wrap">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>3D 立体透视与面/边/顶点计数器</h3>
      <p>旋转 5 种二年级核心立体，开启<b>透视模式</b>，点击特征按钮逐一数清平面、曲面、边与顶点！</p>
    </div>
    <div class="lab-presets" id="s2sp-solid-btns">
      <button type="button" class="btn btn-soft btn-xs active" onclick="s2SpPickSolid('cube')">🧊 正方体</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2SpPickSolid('cuboid')">📦 长方体</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2SpPickSolid('pyramid')">🔺 正方棱锥体</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2SpPickSolid('cylinder')">🥫 圆柱体</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2SpPickSolid('cone')">🎉 圆锥体</button>
    </div>
    <div class="frac-sliders">
      <label>旋转角度：<b id="s2sp-yaw-val">35°</b> <input type="range" id="s2sp-yaw" min="0" max="360" value="35" oninput="s2SpSetYaw(Number(this.value))"></label>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-xray" onclick="s2SpToggleXray()">🔍 透视模式 (X-Ray)</button>
      <button type="button" class="btn btn-soft btn-xs active" id="s2sp-hi-all" onclick="s2SpHighlight('all')">全部</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-hi-flat" onclick="s2SpHighlight('flat')">🔵 平面</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-hi-curved" onclick="s2SpHighlight('curved')">🟠 曲面</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-hi-straightEdge" onclick="s2SpHighlight('straightEdge')">🟢 直边</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-hi-curvedEdge" onclick="s2SpHighlight('curvedEdge')">🟣 曲边</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2sp-hi-vertex" onclick="s2SpHighlight('vertex')">🔴 顶点</button>
    </div>
    <div class="s2sp-stage" id="s2sp-3d-svg"></div>
    <div id="s2sp-zero-msg"></div>
    <div class="s2sp-idcard" id="s2sp-idcard"></div>
    <div class="lab-readout" id="s2sp-everyday"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>立体展开图（Net）与平面配对器</h3>
      <p>拖动滑块模拟<b>展开 ↔ 折叠</b>，点击展开图上的任意一面，查看它是什么 2D 平面图形与对面位置！</p>
    </div>
    <div class="frac-sliders">
      <label>折叠进度：<b id="s2sp-fold-val">0%（完全展开）</b> <input type="range" id="s2sp-fold" min="0" max="100" value="0" oninput="s2SpSetFold(Number(this.value))"></label>
    </div>
    <div class="s2sp-stage" id="s2sp-net-svg"></div>
    <div class="lab-readout" id="s2sp-net-info"></div>
  </section>
</div>
"""

LAB_JS_S2_SPACE_3D = """
const s2SpSolids = {
  cube: {
    zh: '正方体', en: 'Cube', flat: 6, curved: 0, straightEdge: 12, curvedEdge: 0, vertex: 8,
    netDesc: '6 个大小相同的正方形', objects: '🎲 骰子 · 🧊 冰块 · 📦 魔方',
    netFaces: [
      { id: 0, name: '顶面', shape: '正方形', opp: 5 },
      { id: 1, name: '左面', shape: '正方形', opp: 3 },
      { id: 2, name: '底面', shape: '正方形', opp: 4 },
      { id: 3, name: '右面', shape: '正方形', opp: 1 },
      { id: 4, name: '后面', shape: '正方形', opp: 2 },
      { id: 5, name: '前面', shape: '正方形', opp: 0 }
    ]
  },
  cuboid: {
    zh: '长方体', en: 'Cuboid', flat: 6, curved: 0, straightEdge: 12, curvedEdge: 0, vertex: 8,
    netDesc: '4 个长方形 + 2 个正方形（或 6 个长方形）', objects: '📚 课本 · 🧱 砖块 · 🧃 包装盒',
    netFaces: [
      { id: 0, name: '顶面', shape: '长方形', opp: 5 },
      { id: 1, name: '左面', shape: '正方形/长方形', opp: 3 },
      { id: 2, name: '底面', shape: '长方形', opp: 4 },
      { id: 3, name: '右面', shape: '正方形/长方形', opp: 1 },
      { id: 4, name: '后面', shape: '长方形', opp: 2 },
      { id: 5, name: '前面', shape: '长方形', opp: 0 }
    ]
  },
  pyramid: {
    zh: '正方棱锥体', en: 'Square Pyramid', flat: 5, curved: 0, straightEdge: 8, curvedEdge: 0, vertex: 5,
    netDesc: '1 个正方形 + 4 个三角形', objects: '⛺ 帐篷 · 🏜️ 金字塔 · 🍙 粽子模型',
    netFaces: [
      { id: 0, name: '正方形底面', shape: '正方形', opp: null },
      { id: 1, name: '上侧面', shape: '三角形', opp: 3 },
      { id: 2, name: '右侧面', shape: '三角形', opp: 4 },
      { id: 3, name: '下侧面', shape: '三角形', opp: 1 },
      { id: 4, name: '左侧面', shape: '三角形', opp: 2 }
    ]
  },
  cylinder: {
    zh: '圆柱体', en: 'Cylinder', flat: 2, curved: 1, straightEdge: 0, curvedEdge: 2, vertex: 0,
    netDesc: '2 个圆形 + 1 个长方形（曲面展开）', objects: '🥫 汽水罐 · 🔋 电池 · 🥁 鼓',
    netFaces: [
      { id: 0, name: '侧面（曲面展开）', shape: '长方形', opp: null },
      { id: 1, name: '上底面', shape: '圆形', opp: 2 },
      { id: 2, name: '下底面', shape: '圆形', opp: 1 }
    ]
  },
  cone: {
    zh: '圆锥体', en: 'Cone', flat: 1, curved: 1, straightEdge: 0, curvedEdge: 1, vertex: 1,
    netDesc: '1 个圆形 + 1 个扇形（曲面展开）', objects: '🍦 冰淇淋筒 · 🎉 派对帽 · 🚧 路锥',
    netFaces: [
      { id: 0, name: '侧面（曲面展开）', shape: '扇形', opp: null },
      { id: 1, name: '圆形底面', shape: '圆形', opp: null }
    ]
  }
};
const s2SpState = { solid: 'cube', yaw: 35, xray: false, hi: 'all', fold: 0, selectedFace: 0 };

function s2SpTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2SpProj(p, yawDeg) {
  const yr = yawDeg * Math.PI / 180;
  const pr = 24 * Math.PI / 180;
  const x1 = p[0] * Math.cos(yr) + p[2] * Math.sin(yr);
  const z1 = -p[0] * Math.sin(yr) + p[2] * Math.cos(yr);
  const y2 = p[1] * Math.cos(pr) - z1 * Math.sin(pr);
  const z2 = p[1] * Math.sin(pr) + z1 * Math.cos(pr);
  return [130 + x1, 112 - y2, z2];
}
function s2SpRender3D() {
  const { solid, yaw, xray, hi } = s2SpState;
  const meta = s2SpSolids[solid];
  const fCol = hi === 'flat' ? '#3b82f6' : '#38bdf8';
  const cCol = hi === 'curved' ? '#f97316' : '#38bdf8';
  const eCol = hi === 'straightEdge' ? '#10b981' : '#0c4a6e';
  const ceCol = hi === 'curvedEdge' ? '#a855f7' : '#0c4a6e';
  const eW = hi === 'straightEdge' ? 3.4 : 2;
  const ceW = hi === 'curvedEdge' ? 3.8 : 2.2;
  const fOp = xray ? 0.32 : (hi === 'flat' ? 0.9 : 0.78);

  let els = '';
  let pts2d = [];

  if (solid === 'cube' || solid === 'cuboid') {
    const sx = solid === 'cuboid' ? 68 : 48, sy = 44, sz = solid === 'cuboid' ? 38 : 48;
    const verts = [
      [-sx,-sy,-sz],[sx,-sy,-sz],[sx,sy,-sz],[-sx,sy,-sz],
      [-sx,-sy,sz],[sx,-sy,sz],[sx,sy,sz],[-sx,sy,sz]
    ];
    pts2d = verts.map(v => s2SpProj(v, yaw));
    const faces = [
      [0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[0,3,7,4],[1,2,6,5]
    ].map(f => ({ f, z: f.reduce((s, i) => s + pts2d[i][2], 0) / f.length }))
     .sort((a, b) => a.z - b.z);
    faces.forEach((fc, idx) => {
      const pStr = fc.f.map(i => `${pts2d[i][0].toFixed(1)},${pts2d[i][1].toFixed(1)}`).join(' ');
      const shade = idx >= 4 ? (hi === 'flat' ? '#60a5fa' : '#93c5fd') : fCol;
      els += `<polygon points="${pStr}" fill="${shade}" fill-opacity="${fOp}" stroke="${eCol}" stroke-width="${eW}" stroke-linejoin="round"/>`;
    });
  } else if (solid === 'pyramid') {
    const s = 54, y0 = -38, yApex = 62;
    const verts = [[0, yApex, 0], [-s, y0, -s], [s, y0, -s], [s, y0, s], [-s, y0, s]];
    pts2d = verts.map(v => s2SpProj(v, yaw));
    const faces = [[1,2,3,4],[0,1,2],[0,2,3],[0,3,4],[0,4,1]]
      .map(f => ({ f, z: f.reduce((acc, i) => acc + pts2d[i][2], 0) / f.length }))
      .sort((a, b) => a.z - b.z);
    faces.forEach((fc, idx) => {
      const pStr = fc.f.map(i => `${pts2d[i][0].toFixed(1)},${pts2d[i][1].toFixed(1)}`).join(' ');
      const shade = idx >= 3 ? (hi === 'flat' ? '#60a5fa' : '#7dd3fc') : fCol;
      els += `<polygon points="${pStr}" fill="${shade}" fill-opacity="${fOp}" stroke="${eCol}" stroke-width="${eW}" stroke-linejoin="round"/>`;
    });
  } else if (solid === 'cylinder') {
    const cx = 130, rx = 50, ry = 16, yT = 56, yB = 160;
    const bodyOp = xray ? 0.28 : (hi === 'curved' ? 0.88 : 0.72);
    els += `<path d="M${cx - rx},${yT} L${cx - rx},${yB} A${rx},${ry} 0 0,0 ${cx + rx},${yB} L${cx + rx},${yT} Z" fill="${cCol}" fill-opacity="${bodyOp}" stroke="#0c4a6e" stroke-width="2"/>`;
    els += `<ellipse cx="${cx}" cy="${yB}" rx="${rx}" ry="${ry}" fill="${hi === 'flat' ? '#3b82f6' : 'none'}" fill-opacity="${hi === 'flat' ? 0.55 : 0}" stroke="${ceCol}" stroke-width="${ceW}" stroke-dasharray="${xray ? '4,3' : 'none'}"/>`;
    els += `<ellipse cx="${cx}" cy="${yT}" rx="${rx}" ry="${ry}" fill="${hi === 'flat' ? '#3b82f6' : '#bae6fd'}" fill-opacity="${xray ? 0.4 : 0.85}" stroke="${ceCol}" stroke-width="${ceW}"/>`;
  } else {
    const cx = 130, rx = 54, ry = 17, yA = 34, yB = 162;
    const bodyOp = xray ? 0.28 : (hi === 'curved' ? 0.88 : 0.74);
    els += `<path d="M${cx},${yA} L${cx - rx},${yB} A${rx},${ry} 0 0,0 ${cx + rx},${yB} Z" fill="${cCol}" fill-opacity="${bodyOp}" stroke="#0c4a6e" stroke-width="2"/>`;
    els += `<ellipse cx="${cx}" cy="${yB}" rx="${rx}" ry="${ry}" fill="${hi === 'flat' ? '#3b82f6' : 'none'}" fill-opacity="${hi === 'flat' ? 0.55 : 0}" stroke="${ceCol}" stroke-width="${ceW}" stroke-dasharray="${xray ? '4,3' : 'none'}"/>`;
    pts2d = [[cx, yA, 10]];
  }

  if (hi === 'vertex' && pts2d.length) {
    pts2d.forEach(p => {
      els += `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="5.5" fill="#ef4444" stroke="#ffffff" stroke-width="1.6"/>`;
    });
  }
  document.getElementById('s2sp-3d-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" style="max-width:260px;">${els}</svg>`;

  const keys = [
    { k: 'flat', lbl: '平面', col: '#3b82f6', val: meta.flat },
    { k: 'curved', lbl: '曲面', col: '#f97316', val: meta.curved },
    { k: 'straightEdge', lbl: '直边', col: '#10b981', val: meta.straightEdge },
    { k: 'curvedEdge', lbl: '曲边', col: '#a855f7', val: meta.curvedEdge },
    { k: 'vertex', lbl: '顶点', col: '#ef4444', val: meta.vertex }
  ];
  const activeMeta = keys.find(x => x.k === hi);
  document.getElementById('s2sp-zero-msg').innerHTML =
    (activeMeta && activeMeta.val === 0)
      ? `<div class="s2sp-note">提示：${meta.zh}没有${activeMeta.lbl}哦（0 个）！</div>`
      : '';

  document.getElementById('s2sp-idcard').innerHTML = keys.map(it =>
    `<button type="button" class="s2sp-stat ${hi === it.k ? 'active' : ''}" style="border-color:${hi === it.k ? it.col : '#cbd5e1'};" onclick="s2SpHighlight('${it.k}')">` +
    `<div class="s2sp-stat-k">${it.lbl}</div><div class="s2sp-stat-v" style="color:${it.col};">${it.val}</div></button>`
  ).join('');

  document.getElementById('s2sp-everyday').innerHTML =
    `<div class="ro-row"><span class="ro-k">立体名称</span><span class="ro-v big">${meta.zh}（${meta.en}）</span></div>` +
    `<div class="ro-row"><span class="ro-k">生活物品</span><span class="ro-v">${meta.objects}</span></div>`;

  const solidOrder = ['cube','cuboid','pyramid','cylinder','cone'];
  document.querySelectorAll('#s2sp-solid-btns button').forEach((b, i) => {
    b.classList.toggle('active', solidOrder[i] === solid);
  });
  document.getElementById('s2sp-xray').classList.toggle('active', xray);
  ['all','flat','curved','straightEdge','curvedEdge','vertex'].forEach(k => {
    const el = document.getElementById('s2sp-hi-' + k);
    if (el) el.classList.toggle('active', hi === k);
  });
}
function s2SpRenderNet() {
  const { solid, fold, selectedFace } = s2SpState;
  const meta = s2SpSolids[solid];
  const fIdx = Math.min(selectedFace, meta.netFaces.length - 1);
  const fObj = meta.netFaces[fIdx];
  const t = fold / 100;
  const sc = 1 - t * 0.45;
  const stageLbl = fold < 15 ? '完全展开' : (fold < 85 ? '正在折叠...' : '拼成立体！');
  document.getElementById('s2sp-fold-val').textContent = `${fold}%（${stageLbl}）`;

  const fillFor = idx => {
    if (idx === fIdx) return '#0d9488';
    if (fObj.opp === idx) return '#f59e0b';
    return '#e0f2fe';
  };
  const txtCol = idx => (idx === fIdx || fObj.opp === idx) ? '#ffffff' : '#0f172a';
  let els = '';

  if (solid === 'cube') {
    const s = 44, ox = 92, oy = 84;
    const boxes = [
      { id: 0, x: ox, y: oy - s * sc, w: s, h: s * sc },
      { id: 1, x: ox - s * sc, y: oy, w: s * sc, h: s },
      { id: 2, x: ox, y: oy, w: s, h: s },
      { id: 3, x: ox + s, y: oy, w: s * sc, h: s },
      { id: 4, x: ox + s + s * sc, y: oy, w: s * sc, h: s },
      { id: 5, x: ox, y: oy + s, w: s, h: s * sc }
    ];
    boxes.forEach(b => {
      els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(${b.id})"><rect x="${b.x.toFixed(1)}" y="${b.y.toFixed(1)}" width="${b.w.toFixed(1)}" height="${b.h.toFixed(1)}" fill="${fillFor(b.id)}" stroke="#0f172a" stroke-width="2"/><text x="${(b.x + b.w / 2).toFixed(1)}" y="${(b.y + b.h / 2 + 4).toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(b.id)}" text-anchor="middle">${b.id + 1}</text></g>`;
    });
  } else if (solid === 'cuboid') {
    const L = 56, H = 44, W = 28, ox = 84, oy = 86;
    const boxes = [
      { id: 0, x: ox, y: oy - W * sc, w: L, h: W * sc },
      { id: 1, x: ox - W * sc, y: oy, w: W * sc, h: H },
      { id: 2, x: ox, y: oy, w: L, h: H },
      { id: 3, x: ox + L, y: oy, w: W * sc, h: H },
      { id: 4, x: ox + L + W * sc, y: oy, w: L * sc, h: H },
      { id: 5, x: ox, y: oy + H, w: L, h: W * sc }
    ];
    boxes.forEach(b => {
      els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(${b.id})"><rect x="${b.x.toFixed(1)}" y="${b.y.toFixed(1)}" width="${b.w.toFixed(1)}" height="${b.h.toFixed(1)}" fill="${fillFor(b.id)}" stroke="#0f172a" stroke-width="2"/><text x="${(b.x + b.w / 2).toFixed(1)}" y="${(b.y + b.h / 2 + 4).toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(b.id)}" text-anchor="middle">${b.id + 1}</text></g>`;
    });
  } else if (solid === 'pyramid') {
    const cx = 150, cy = 110, s = 26, tip = 50 * sc;
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(0)"><rect x="${cx - s}" y="${cy - s}" width="${2 * s}" height="${2 * s}" fill="${fillFor(0)}" stroke="#0f172a" stroke-width="2"/><text x="${cx}" y="${cy + 4}" font-size="11" font-weight="800" fill="${txtCol(0)}" text-anchor="middle">底</text></g>`;
    const tris = [
      { id: 1, pts: `${cx - s},${cy - s} ${cx + s},${cy - s} ${cx},${(cy - s - tip).toFixed(1)}`, tx: cx, ty: cy - s - tip * 0.4 },
      { id: 2, pts: `${cx + s},${cy - s} ${cx + s},${cy + s} ${(cx + s + tip).toFixed(1)},${cy}`, tx: cx + s + tip * 0.4, ty: cy + 4 },
      { id: 3, pts: `${cx + s},${cy + s} ${cx - s},${cy + s} ${cx},${(cy + s + tip).toFixed(1)}`, tx: cx, ty: cy + s + tip * 0.45 },
      { id: 4, pts: `${cx - s},${cy + s} ${cx - s},${cy - s} ${(cx - s - tip).toFixed(1)},${cy}`, tx: cx - s - tip * 0.4, ty: cy + 4 }
    ];
    tris.forEach(tr => {
      els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(${tr.id})"><polygon points="${tr.pts}" fill="${fillFor(tr.id)}" stroke="#0f172a" stroke-width="2"/><text x="${tr.tx.toFixed(1)}" y="${tr.ty.toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(tr.id)}" text-anchor="middle">${tr.id}</text></g>`;
    });
  } else if (solid === 'cylinder') {
    const rw = 160 * (1 - t * 0.3), rx = 150 - rw / 2, r = 24;
    const ry = r * (1 - t * 0.45);
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(0)"><rect x="${rx.toFixed(1)}" y="78" width="${rw.toFixed(1)}" height="64" fill="${fillFor(0)}" stroke="#0f172a" stroke-width="2"/><text x="150" y="114" font-size="12" font-weight="800" fill="${txtCol(0)}" text-anchor="middle">侧面</text></g>`;
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(1)"><ellipse cx="150" cy="${(78 - ry).toFixed(1)}" rx="${r}" ry="${ry.toFixed(1)}" fill="${fillFor(1)}" stroke="#0f172a" stroke-width="2"/><text x="150" y="${(78 - ry + 4).toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(1)}" text-anchor="middle">上圆</text></g>`;
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(2)"><ellipse cx="150" cy="${(142 + ry).toFixed(1)}" rx="${r}" ry="${ry.toFixed(1)}" fill="${fillFor(2)}" stroke="#0f172a" stroke-width="2"/><text x="150" y="${(142 + ry + 4).toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(2)}" text-anchor="middle">下圆</text></g>`;
  } else {
    const ax = 150, ay = 24, rs = 86, spread = 60 * (1 - t * 0.45);
    const r1 = (90 - spread) * Math.PI / 180, r2 = (90 + spread) * Math.PI / 180;
    const x1 = ax + rs * Math.cos(r1), y1 = ay + rs * Math.sin(r1);
    const x2 = ax + rs * Math.cos(r2), y2 = ay + rs * Math.sin(r2);
    const rb = 28, rby = rb * (1 - t * 0.45);
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(0)"><path d="M${ax},${ay} L${x1.toFixed(1)},${y1.toFixed(1)} A${rs},${rs} 0 0,1 ${x2.toFixed(1)},${y2.toFixed(1)} Z" fill="${fillFor(0)}" stroke="#0f172a" stroke-width="2"/><text x="${ax}" y="${ay + 56}" font-size="12" font-weight="800" fill="${txtCol(0)}" text-anchor="middle">扇形侧面</text></g>`;
    els += `<g class="s2sp-net-face" onclick="s2SpPickNetFace(1)"><ellipse cx="${ax}" cy="${(ay + rs + rby + 2).toFixed(1)}" rx="${rb}" ry="${rby.toFixed(1)}" fill="${fillFor(1)}" stroke="#0f172a" stroke-width="2"/><text x="${ax}" y="${(ay + rs + rby + 6).toFixed(1)}" font-size="11" font-weight="800" fill="${txtCol(1)}" text-anchor="middle">圆底</text></g>`;
  }

  document.getElementById('s2sp-net-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 220" style="max-width:300px;">${els}</svg>`;

  const oppTxt = fObj.opp !== null ? `橙色为对面（${meta.netFaces[fObj.opp].name}）` : '无对称对面';
  document.getElementById('s2sp-net-info').innerHTML =
    `<div class="ro-row"><span class="ro-k">展开图组成</span><span class="ro-v big">${meta.netDesc}</span></div>` +
    `<div class="ro-row"><span class="ro-k">已选平面</span><span class="ro-v">${fObj.name}（<b>${fObj.shape}</b>）· ${oppTxt}</span></div>`;
}
function s2SpPickSolid(id) {
  s2SpState.solid = s2SpSolids[id] ? id : 'cube';
  s2SpState.selectedFace = 0;
  s2SpTone(580);
  s2SpRender3D();
  s2SpRenderNet();
}
function s2SpSetYaw(deg) {
  s2SpState.yaw = deg;
  document.getElementById('s2sp-yaw-val').textContent = deg + '°';
  s2SpRender3D();
}
function s2SpToggleXray() {
  s2SpState.xray = !s2SpState.xray;
  s2SpTone(540);
  s2SpRender3D();
}
function s2SpHighlight(k) {
  s2SpState.hi = k;
  s2SpTone(600);
  s2SpRender3D();
}
function s2SpSetFold(v) {
  s2SpState.fold = v;
  s2SpRenderNet();
}
function s2SpPickNetFace(idx) {
  s2SpState.selectedFace = idx;
  s2SpTone(640);
  s2SpRenderNet();
}
function initConceptLab() {
  s2SpRender3D();
  s2SpRenderNet();
}
"""

LAB_HTML_S2_DATA_CHARTS = """
<style>
.s2dc-wrap .s2dc-tally-list { display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; }
.s2dc-wrap .s2dc-tally-row { display: grid; grid-template-columns: 96px 76px 1fr 44px; gap: 8px; align-items: center; background: #f8fafc; border: 1.5px solid var(--line, #e2e8f0); border-radius: 10px; padding: 6px 10px; }
.s2dc-wrap .s2dc-lbl { font-weight: 800; font-size: 0.88rem; }
.s2dc-wrap .s2dc-btns { display: flex; gap: 4px; }
.s2dc-wrap .s2dc-btn { width: 30px; height: 28px; border-radius: 8px; border: 1.5px solid #cbd5e1; background: #fff; font-weight: 900; cursor: pointer; }
.s2dc-wrap .s2dc-btn:hover { border-color: var(--accent, #0d9488); color: var(--accent-dark, #0f766e); }
.s2dc-wrap .s2dc-cnt { font-weight: 900; font-size: 1.05rem; text-align: right; color: var(--accent-dark, #0f766e); }
.s2dc-wrap .s2dc-svg-wrap svg { width: 100%; max-width: 420px; height: auto; display: block; margin: 0 auto; }
@media (max-width: 680px) { .s2dc-wrap .s2dc-tally-row { grid-template-columns: 82px 68px 1fr 34px; padding: 6px; gap: 4px; } }
</style>
<div class="lab-grid s2dc-wrap">
  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>互动计数记录表（Tally Clicker）</h3>
      <p>点击 <b>+ / −</b> 增减人数，实时观察<b>五画计数符号</b>、条形统计图与象形统计图联动更新！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs active" id="s2dc-ds-0" onclick="s2DcSetDataset(0)">🍎 最爱的水果</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2dc-ds-1" onclick="s2DcSetDataset(1)">⚽ 课外运动</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2dc-ds-2" onclick="s2DcSetDataset(2)">📚 喜爱的读物</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2DcRandom()">🎲 随机数据</button>
      <button type="button" class="btn btn-soft btn-xs" onclick="s2DcReset()">↺ 重置</button>
    </div>
    <div class="s2dc-tally-list" id="s2dc-tally-list"></div>
    <div class="lab-readout" id="s2dc-summary"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>竖式 &amp; 横式条形统计图</h3>
      <p>一键切换<b>竖式</b>与<b>横式</b>条形图，练习读取横轴、纵轴与数值差异！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs active" id="s2dc-or-v" onclick="s2DcSetOrient('v')">📊 竖式条形图</button>
      <button type="button" class="btn btn-soft btn-xs" id="s2dc-or-h" onclick="s2DcSetOrient('h')">📶 横式条形图</button>
    </div>
    <div class="s2dc-svg-wrap" id="s2dc-bar-svg"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>象形统计图（支持半个图标）</h3>
      <p>切换图例比例，当 <b>1 个图标 = 2 人</b> 且数据为奇数时，会出现<b>半个图标</b>！</p>
    </div>
    <div class="lab-presets">
      <button type="button" class="btn btn-soft btn-xs" id="s2dc-sc-1" onclick="s2DcSetScale(1)">1 个图标 = 1 人</button>
      <button type="button" class="btn btn-soft btn-xs active" id="s2dc-sc-2" onclick="s2DcSetScale(2)">1 个图标 = 2 人（含半格!）</button>
    </div>
    <div class="s2dc-svg-wrap" id="s2dc-picto-svg"></div>
  </section>
</div>
"""

LAB_JS_S2_DATA_CHARTS = """
const s2DcPresets = [
  [
    { label: '苹果', icon: '🍎', color: '#ef4444', count: 7 },
    { label: '香蕉', icon: '🍌', color: '#eab308', count: 4 },
    { label: '橙子', icon: '🍊', color: '#f97316', count: 5 },
    { label: '葡萄', icon: '🍇', color: '#8b5cf6', count: 6 }
  ],
  [
    { label: '羽毛球', icon: '🏸', color: '#0d9488', count: 9 },
    { label: '足球', icon: '⚽', color: '#2563eb', count: 6 },
    { label: '跳绳', icon: '🏃', color: '#f59e0b', count: 5 },
    { label: '游泳', icon: '🏊', color: '#06b6d4', count: 4 }
  ],
  [
    { label: '故事书', icon: '📖', color: '#2563eb', count: 8 },
    { label: '漫画', icon: '🎨', color: '#ec4899', count: 7 },
    { label: '科学书', icon: '🔬', color: '#10b981', count: 5 },
    { label: '绘本', icon: '📘', color: '#8b5cf6', count: 3 }
  ]
];
const s2DcState = {
  datasetIdx: 0,
  items: s2DcPresets[0].map(x => Object.assign({}, x)),
  barOrient: 'v',
  pictoScale: 2
};

function s2DcTone(f, d) { if (typeof playTone === 'function') playTone(f, d || 0.06); }
function s2DcTallySvg(cnt) {
  if (cnt <= 0) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 28" style="width:40px;height:28px;display:block;"><line x1="10" y1="14" x2="28" y2="14" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/></svg>`;
  }
  const full = Math.floor(cnt / 5), rem = cnt % 5;
  const clusters = full + (rem ? 1 : 0);
  const w = Math.max(40, clusters * 34 + 8);
  let els = '';
  for (let c = 0; c < clusters; c++) {
    const gx = 6 + c * 34;
    const strokes = c < full ? 4 : rem;
    for (let k = 0; k < strokes; k++) {
      const lx = gx + k * 6;
      els += `<line x1="${lx}" y1="4" x2="${lx}" y2="24" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/>`;
    }
    if (c < full) {
      els += `<line x1="${gx - 3}" y1="22" x2="${gx + 21}" y2="6" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>`;
    }
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} 28" style="width:${Math.min(w, 160)}px;max-width:100%;height:28px;display:block;">${els}</svg>`;
}
function s2DcRenderAll() {
  const items = s2DcState.items;
  [0,1,2].forEach(i => {
    const b = document.getElementById('s2dc-ds-' + i);
    if (b) b.classList.toggle('active', s2DcState.datasetIdx === i);
  });
  document.getElementById('s2dc-or-v').classList.toggle('active', s2DcState.barOrient === 'v');
  document.getElementById('s2dc-or-h').classList.toggle('active', s2DcState.barOrient === 'h');
  document.getElementById('s2dc-sc-1').classList.toggle('active', s2DcState.pictoScale === 1);
  document.getElementById('s2dc-sc-2').classList.toggle('active', s2DcState.pictoScale === 2);

  document.getElementById('s2dc-tally-list').innerHTML = items.map((it, idx) =>
    `<div class="s2dc-tally-row">` +
    `<div class="s2dc-lbl">${it.icon} ${it.label}</div>` +
    `<div class="s2dc-btns"><button type="button" class="s2dc-btn" onclick="s2DcStep(${idx},-1)">−</button><button type="button" class="s2dc-btn" onclick="s2DcStep(${idx},1)">+</button></div>` +
    `<div>${s2DcTallySvg(it.count)}</div>` +
    `<div class="s2dc-cnt">${it.count}</div></div>`
  ).join('');

  const total = items.reduce((s, x) => s + x.count, 0);
  const maxV = Math.max(...items.map(x => x.count));
  const minV = Math.min(...items.map(x => x.count));
  const maxNames = items.filter(x => x.count === maxV).map(x => x.label).join('、');
  const minNames = items.filter(x => x.count === minV).map(x => x.label).join('、');
  document.getElementById('s2dc-summary').innerHTML =
    `<div class="ro-row"><span class="ro-k">总人数</span><span class="ro-v big">${total} 人</span></div>` +
    `<div class="ro-row"><span class="ro-k">最多 / 最少</span><span class="ro-v">最多：<b>${maxNames}（${maxV} 人）</b> · 最少：<b>${minNames}（${minV} 人）</b></span></div>` +
    `<div class="ro-row"><span class="ro-k">相差</span><span class="ro-v">${maxV} − ${minV} = <b>${maxV - minV} 人</b></span></div>`;

  // Bar Chart SVG
  const topMax = Math.max(8, Math.ceil(maxV / 2) * 2);
  let bEls = `<rect x="1" y="1" width="358" height="228" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>`;
  if (s2DcState.barOrient === 'v') {
    const pL = 38, pR = 16, pT = 22, pB = 38, pW = 360 - pL - pR, pH = 230 - pT - pB, yBase = pT + pH;
    for (let v = 0; v <= topMax; v += 2) {
      const y = yBase - (v / topMax) * pH;
      bEls += `<line x1="${pL}" y1="${y.toFixed(1)}" x2="${360 - pR}" y2="${y.toFixed(1)}" stroke="#cbd5e1" stroke-dasharray="3,3"/>`;
      bEls += `<text x="${pL - 6}" y="${(y + 4).toFixed(1)}" font-size="10" font-weight="700" fill="#475569" text-anchor="end">${v}</text>`;
    }
    const slot = pW / items.length, bw = Math.min(44, slot * 0.56);
    items.forEach((it, i) => {
      const cx = pL + (i + 0.5) * slot;
      const bh = (it.count / topMax) * pH;
      bEls += `<rect x="${(cx - bw / 2).toFixed(1)}" y="${(yBase - bh).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" rx="4" fill="${it.color}" fill-opacity="0.88"/>`;
      bEls += `<text x="${cx.toFixed(1)}" y="${Math.max(pT + 10, yBase - bh - 5).toFixed(1)}" font-size="11" font-weight="900" fill="#0f172a" text-anchor="middle">${it.count}</text>`;
      bEls += `<text x="${cx.toFixed(1)}" y="${yBase + 18}" font-size="11" font-weight="800" fill="#0f172a" text-anchor="middle">${it.icon}${it.label}</text>`;
    });
    bEls += `<line x1="${pL}" y1="${pT}" x2="${pL}" y2="${yBase}" stroke="#334155" stroke-width="2"/>`;
    bEls += `<line x1="${pL}" y1="${yBase}" x2="${360 - pR}" y2="${yBase}" stroke="#334155" stroke-width="2"/>`;
  } else {
    const pL = 74, pR = 26, pT = 18, pB = 34, pW = 360 - pL - pR, pH = 230 - pT - pB, yBase = pT + pH;
    for (let v = 0; v <= topMax; v += 2) {
      const x = pL + (v / topMax) * pW;
      bEls += `<line x1="${x.toFixed(1)}" y1="${pT}" x2="${x.toFixed(1)}" y2="${yBase}" stroke="#cbd5e1" stroke-dasharray="3,3"/>`;
      bEls += `<text x="${x.toFixed(1)}" y="${yBase + 16}" font-size="10" font-weight="700" fill="#475569" text-anchor="middle">${v}</text>`;
    }
    const slot = pH / items.length, bh = Math.min(24, slot * 0.62);
    items.forEach((it, i) => {
      const cy = pT + (i + 0.5) * slot;
      const bw = (it.count / topMax) * pW;
      bEls += `<rect x="${pL}" y="${(cy - bh / 2).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" rx="4" fill="${it.color}" fill-opacity="0.88"/>`;
      bEls += `<text x="${pL - 6}" y="${(cy + 4).toFixed(1)}" font-size="11" font-weight="800" fill="#0f172a" text-anchor="end">${it.label}</text>`;
      bEls += `<text x="${(pL + bw + 6).toFixed(1)}" y="${(cy + 4).toFixed(1)}" font-size="11" font-weight="900" fill="#0f172a">${it.count}</text>`;
    });
    bEls += `<line x1="${pL}" y1="${pT}" x2="${pL}" y2="${yBase}" stroke="#334155" stroke-width="2"/>`;
    bEls += `<line x1="${pL}" y1="${yBase}" x2="${360 - pR}" y2="${yBase}" stroke="#334155" stroke-width="2"/>`;
  }
  document.getElementById('s2dc-bar-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 230">${bEls}</svg>`;

  // Pictograph SVG with unique <clipPath> for half-icons
  const sc = s2DcState.pictoScale;
  const maxSlots = Math.max(1, ...items.map(it => Math.ceil(it.count / sc)));
  const lblW = 74, trackW = 266;
  const cw = Math.min(28, trackW / maxSlots);
  const fs = Math.min(20, Math.max(12, cw - 3));
  let pDefs = '', pEls = `<rect x="1" y="1" width="358" height="218" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6"/>`;
  pEls += `<line x1="${lblW}" y1="6" x2="${lblW}" y2="182" stroke="#cbd5e1" stroke-width="1.4"/>`;
  items.forEach((it, idx) => {
    const ry = 8 + idx * 44;
    if (idx > 0) pEls += `<line x1="2" y1="${ry}" x2="358" y2="${ry}" stroke="#e2e8f0" stroke-width="1.2"/>`;
    pEls += `<text x="${lblW - 8}" y="${ry + 26}" font-size="11.5" font-weight="800" fill="#0f172a" text-anchor="end">${it.label}</text>`;
    const full = Math.floor(it.count / sc);
    const hasHalf = sc === 2 && (it.count % 2 === 1);
    const iy = ry + 28;
    for (let j = 0; j < full; j++) {
      const ix = lblW + 10 + (j + 0.5) * cw;
      pEls += `<text x="${ix.toFixed(1)}" y="${iy}" font-size="${fs.toFixed(1)}" text-anchor="middle">${it.icon}</text>`;
    }
    if (hasHalf) {
      const ix = lblW + 10 + (full + 0.5) * cw;
      const cid = `s2dc-half-${idx}`;
      const bx = ix - cw / 2;
      pDefs += `<clipPath id="${cid}"><rect x="${bx.toFixed(1)}" y="${ry + 4}" width="${(cw / 2).toFixed(1)}" height="36"/></clipPath>`;
      pEls += `<g clip-path="url(#${cid})"><text x="${ix.toFixed(1)}" y="${iy}" font-size="${fs.toFixed(1)}" text-anchor="middle">${it.icon}</text></g>`;
      pEls += `<line x1="${ix.toFixed(1)}" y1="${ry + 8}" x2="${ix.toFixed(1)}" y2="${ry + 36}" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="2,2"/>`;
    }
  });
  pEls += `<line x1="2" y1="184" x2="358" y2="184" stroke="#cbd5e1" stroke-width="1.4"/>`;
  pEls += `<text x="180" y="206" font-size="11.5" font-weight="800" fill="#475569" text-anchor="middle">图例：每个图标代表 ${sc} 位同学${sc === 2 ? '（半个图标代表 1 位）' : ''}</text>`;
  document.getElementById('s2dc-picto-svg').innerHTML =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220">${pDefs ? '<defs>' + pDefs + '</defs>' : ''}${pEls}</svg>`;
}
function s2DcStep(idx, delta) {
  const it = s2DcState.items[idx];
  if (!it) return;
  it.count = Math.max(0, Math.min(16, it.count + delta));
  s2DcTone(520 + it.count * 15);
  s2DcRenderAll();
}
function s2DcSetDataset(idx) {
  s2DcState.datasetIdx = idx;
  s2DcState.items = (s2DcPresets[idx] || s2DcPresets[0]).map(x => Object.assign({}, x));
  s2DcTone(580);
  s2DcRenderAll();
}
function s2DcRandom() {
  s2DcState.items.forEach(it => { it.count = Math.floor(Math.random() * 11) + 2; });
  s2DcTone(640);
  s2DcRenderAll();
}
function s2DcReset() {
  s2DcSetDataset(s2DcState.datasetIdx);
}
function s2DcSetOrient(o) {
  s2DcState.barOrient = o === 'h' ? 'h' : 'v';
  s2DcTone(560);
  s2DcRenderAll();
}
function s2DcSetScale(s) {
  s2DcState.pictoScale = s === 1 ? 1 : 2;
  s2DcTone(600);
  s2DcRenderAll();
}
function initConceptLab() {
  s2DcRenderAll();
}
"""

S2_LABS = {
    "s2_whole_1000": (LAB_HTML_S2_WHOLE_1000, LAB_JS_S2_WHOLE_1000),
    "s2_add_sub": (LAB_HTML_S2_ADD_SUB, LAB_JS_S2_ADD_SUB),
    "s2_mul_div": (LAB_HTML_S2_MUL_DIV, LAB_JS_S2_MUL_DIV),
    "s2_fractions_decimals": (LAB_HTML_S2_FRACTIONS_DECIMALS, LAB_JS_S2_FRACTIONS_DECIMALS),
    "s2_money_myr": (LAB_HTML_S2_MONEY_MYR, LAB_JS_S2_MONEY_MYR),
    "s2_time_clock": (LAB_HTML_S2_TIME_CLOCK, LAB_JS_S2_TIME_CLOCK),
    "s2_measurement": (LAB_HTML_S2_MEASUREMENT, LAB_JS_S2_MEASUREMENT),
    "s2_space_3d": (LAB_HTML_S2_SPACE_3D, LAB_JS_S2_SPACE_3D),
    "s2_data_charts": (LAB_HTML_S2_DATA_CHARTS, LAB_JS_S2_DATA_CHARTS),
}

