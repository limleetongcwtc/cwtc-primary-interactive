# -*- coding: utf-8 -*-
"""
CWTC Primary Interactive Workbook Compiler
Generates TWO strictly separated standalone, offline-ready HTML editions:
  1. Student Edition (edition="student"): zero Teacher Mode, zero answer-fill buttons,
     zero #teacher=1 unlock, zero Teacher Hub/Drive links. Worked explanations unlock
     only after the student solves each question.
  2. Teacher Edition (edition="teacher"): Teacher Mode toggle, full worked solutions,
     one-click Fill Page Answers, Classroom Whiteboard, Drive PPTX link, and a Share
     modal that generates the clean Student Edition deep-link for sending to students.
"""
import json
import os

LAB_HTML_WHOLE_NUMBERS = """
<div class="lab-grid">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>数位与数值建构器 · Place-Value Builder</h3>
      <p>调整下方五个数字，实时观察<b>文字读法</b>、<b>数位分析</b>、<b>数值分析</b>与<b>奇偶性</b>！</p>
    </div>
    <div class="pv-builder" id="pv-builder">
      <div class="pv-col" data-idx="0"><div class="pv-place">万位</div><button class="pv-step" onclick="pvStep(0,1)">▲</button><div class="pv-digit" id="pv-d0">5</div><button class="pv-step" onclick="pvStep(0,-1)">▼</button><div class="pv-val" id="pv-v0">50 000</div></div>
      <div class="pv-col" data-idx="1"><div class="pv-place">千位</div><button class="pv-step" onclick="pvStep(1,1)">▲</button><div class="pv-digit" id="pv-d1">8</div><button class="pv-step" onclick="pvStep(1,-1)">▼</button><div class="pv-val" id="pv-v1">8 000</div></div>
      <div class="pv-col" data-idx="2"><div class="pv-place">百位</div><button class="pv-step" onclick="pvStep(2,1)">▲</button><div class="pv-digit" id="pv-d2">0</div><button class="pv-step" onclick="pvStep(2,-1)">▼</button><div class="pv-val" id="pv-v2">0</div></div>
      <div class="pv-col" data-idx="3"><div class="pv-place">十位</div><button class="pv-step" onclick="pvStep(3,1)">▲</button><div class="pv-digit" id="pv-d3">0</div><button class="pv-step" onclick="pvStep(3,-1)">▼</button><div class="pv-val" id="pv-v3">0</div></div>
      <div class="pv-col" data-idx="4"><div class="pv-place">个位</div><button class="pv-step" onclick="pvStep(4,1)">▲</button><div class="pv-digit" id="pv-d4">4</div><button class="pv-step" onclick="pvStep(4,-1)">▼</button><div class="pv-val" id="pv-v4">4</div></div>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="pvSet([5,8,0,0,4])">58 004</button>
      <button class="btn btn-soft btn-xs" onclick="pvSet([8,0,7,2,3])">80 723</button>
      <button class="btn btn-soft btn-xs" onclick="pvSet([3,0,5,7,8])">30 578</button>
      <button class="btn btn-soft btn-xs" onclick="pvSet([8,4,0,1,9])">84 019</button>
      <button class="btn btn-soft btn-xs" onclick="pvRandom()">🎲 随机五位数</button>
    </div>
    <div class="lab-readout" id="pv-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>近似值「四舍五入」演示器 · Rounding Lab</h3>
      <p>输入任意五位数并选择数位，一眼看清<b>看哪一位</b>、<b>为什么进位或舍去</b>！</p>
    </div>
    <div class="round-controls">
      <label>数目：<input type="number" id="rl-num" value="86372" min="1000" max="99999" oninput="updateRoundLab()"></label>
      <div class="round-btns" id="rl-btns">
        <button class="btn btn-soft btn-xs active" data-place="10" onclick="setRoundPlace(10,this)">十位近似值</button>
        <button class="btn btn-soft btn-xs" data-place="100" onclick="setRoundPlace(100,this)">百位近似值</button>
        <button class="btn btn-soft btn-xs" data-place="1000" onclick="setRoundPlace(1000,this)">千位近似值</button>
        <button class="btn btn-soft btn-xs" data-place="10000" onclick="setRoundPlace(10000,this)">万位近似值</button>
      </div>
    </div>
    <div class="round-visual" id="rl-visual"></div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>加减混合与未知数逆向天平 · Equation Balance Lab</h3>
      <p>课本 J 题和 N 题最容易错的“空格/未知数”，点击下方范例一步步看懂移项规律！</p>
    </div>
    <div class="eq-demo-tabs">
      <button class="btn btn-soft btn-xs active" onclick="showEqDemo(0,this)">□ − 8 072 + 13 098 = 41 362</button>
      <button class="btn btn-soft btn-xs" onclick="showEqDemo(1,this)">47 001 − □ + 5 498 = 32 958</button>
      <button class="btn btn-soft btn-xs" onclick="showEqDemo(2,this)">90 − x = 54（未知数）</button>
      <button class="btn btn-soft btn-xs" onclick="showEqDemo(3,this)">比 Q 多 4 倍 = 5 倍（试卷二 6a）</button>
    </div>
    <div class="eq-demo-stage" id="eq-demo-stage"></div>
  </section>
</div>
"""

LAB_HTML_FRACTIONS = """
<div class="lab-grid">
  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 1</span>
      <h3>假分数 ↔ 带分数可视化切分器</h3>
      <p>拖动滑块改变分子与分母，观察完整圆片与余数分数如何实时互化并约简为最简分数！</p>
    </div>
    <div class="frac-sliders">
      <label>分子 (Numerator): <b id="fl-n-val">13</b>
        <input type="range" id="fl-n" min="1" max="30" value="13" oninput="updateFracLab()">
      </label>
      <label>分母 (Denominator): <b id="fl-d-val">8</b>
        <input type="range" id="fl-d" min="2" max="10" value="8" oninput="updateFracLab()">
      </label>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="setFracLab(13,8)">13/8</button>
      <button class="btn btn-soft btn-xs" onclick="setFracLab(18,4)">18/4（需约简）</button>
      <button class="btn btn-soft btn-xs" onclick="setFracLab(17,3)">17/3</button>
      <button class="btn btn-soft btn-xs" onclick="setFracLab(12,5)">12/5（试卷二）</button>
    </div>
    <div class="frac-pies" id="fl-pies"></div>
    <div class="lab-readout" id="fl-readout"></div>
  </section>

  <section class="lab-card">
    <div class="lab-card-head">
      <span class="lab-tag">实验 2</span>
      <h3>分数 · 小数 · 百分比 10×10 实时方格</h3>
      <p>拖动滑块或点击预设按钮，一眼看透<b>百分比</b>、<b>小数</b>与<b>最简分数</b>的对应关系！</p>
    </div>
    <div class="frac-sliders">
      <label>涂黑格数（共 100 格）: <b id="fdp-val">40</b>%
        <input type="range" id="fdp-range" min="0" max="100" value="40" oninput="updateFdpLab(this.value)">
      </label>
    </div>
    <div class="lab-presets">
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(25)">25% (1/4)</button>
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(40)">40% (2/5)</button>
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(50)">50% (1/2)</button>
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(75)">75% (3/4)</button>
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(80)">80% (4/5)</button>
      <button class="btn btn-soft btn-xs" onclick="updateFdpLab(85)">85% (17/20)</button>
    </div>
    <div class="fdp-stage">
      <div class="fdp-grid" id="fdp-grid"></div>
      <div class="fdp-cards" id="fdp-cards"></div>
    </div>
  </section>

  <section class="lab-card lab-card-wide">
    <div class="lab-card-head">
      <span class="lab-tag">实验 3</span>
      <h3>异分母通分与借位动态演示</h3>
      <p>选择课本典型题型，观察分母如何找出最小公倍数（LCM）通分、以及带分数不够减时如何向整数借 1！</p>
    </div>
    <div class="eq-demo-tabs">
      <button class="btn btn-soft btn-xs active" onclick="showFracDemo(0,this)">1/6 + 2 3/8 + 4（通分至 24）</button>
      <button class="btn btn-soft btn-xs" onclick="showFracDemo(1,this)">7 1/3 − 2 1/2（不够减借位）</button>
      <button class="btn btn-soft btn-xs" onclick="showFracDemo(2,this)">16 − 5 3/8（整数减带分数）</button>
      <button class="btn btn-soft btn-xs" onclick="showFracDemo(3,this)">2 3/8 × 48（化假分数约分）</button>
    </div>
    <div class="eq-demo-stage" id="frac-demo-stage"></div>
  </section>
</div>
"""

LAB_JS_WHOLE_NUMBERS = """
let pvDigits = [5, 8, 0, 0, 4];
let rlPlace = 10;

function numToZh(n) {
  const cn = ['零','一','二','三','四','五','六','七','八','九'];
  const units = ['','十','百','千','万'];
  const s = String(n);
  let out = '', zeroFlag = false;
  for (let i = 0; i < s.length; i++) {
    const d = Number(s[i]);
    const u = units[s.length - 1 - i];
    if (d === 0) { zeroFlag = true; }
    else { if (zeroFlag) { out += '零'; zeroFlag = false; } out += cn[d] + u; }
  }
  return out || '零';
}
function fmtNum(n) { return String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g, ' '); }
function renderPvLab() {
  const mults = [10000, 1000, 100, 10, 1];
  const places = ['个万', '个千', '个百', '个十', '个一'];
  let total = 0;
  pvDigits.forEach((d, i) => {
    const v = d * mults[i];
    total += v;
    document.getElementById('pv-d' + i).textContent = d;
    document.getElementById('pv-v' + i).textContent = fmtNum(v);
  });
  const placeStr = pvDigits.map((d, i) => `${d} ${places[i]}`).join(' + ');
  const valStr = pvDigits.map((d, i) => d * mults[i]).filter(v => v > 0).map(fmtNum).join(' + ') || '0';
  const parity = total % 2 === 0 ? '<span class="badge-even">偶数 (Even)</span>' : '<span class="badge-odd">奇数 (Odd)</span>';
  document.getElementById('pv-readout').innerHTML = `
    <div class="ro-row"><span class="ro-k">数字</span><span class="ro-v big">${fmtNum(total)} ${parity}</span></div>
    <div class="ro-row"><span class="ro-k">文字</span><span class="ro-v">${numToZh(total)}</span></div>
    <div class="ro-row"><span class="ro-k">数位分析</span><span class="ro-v">${placeStr}</span></div>
    <div class="ro-row"><span class="ro-k">数值分析</span><span class="ro-v">${valStr}</span></div>
  `;
}
function pvStep(idx, delta) {
  let v = (pvDigits[idx] + delta + 10) % 10;
  if (idx === 0 && v === 0) v = delta > 0 ? 1 : 9;
  pvDigits[idx] = v;
  playTone(520 + idx * 40, 0.06);
  renderPvLab();
}
function pvSet(arr) { pvDigits = [...arr]; playTone(600, 0.06); renderPvLab(); }
function pvRandom() {
  pvDigits = [Math.floor(Math.random()*9)+1, Math.floor(Math.random()*10), Math.floor(Math.random()*10), Math.floor(Math.random()*10), Math.floor(Math.random()*10)];
  playTone(660, 0.07);
  renderPvLab();
}
function setRoundPlace(p, btn) {
  rlPlace = p;
  document.querySelectorAll('#rl-btns button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  playTone(540, 0.06);
  updateRoundLab();
}
function updateRoundLab() {
  const raw = Math.max(0, Math.min(99999, parseInt(document.getElementById('rl-num').value || '0', 10)));
  const s = String(raw).padStart(5, '0');
  const placeMap = {10: 3, 100: 2, 1000: 1, 10000: 0};
  const placeNames = {10: '十位', 100: '百位', 1000: '千位', 10000: '万位'};
  const targetIdx = placeMap[rlPlace];
  const checkIdx = targetIdx + 1;
  const checkDigit = Number(s[checkIdx]);
  const roundUp = checkDigit >= 5;
  const low = Math.floor(raw / rlPlace) * rlPlace;
  const high = low + rlPlace;
  const ans = roundUp ? high : low;
  const digitBoxes = s.split('').map((ch, idx) => {
    let cls = 'rd-box', tip = '';
    if (idx === targetIdx) { cls += ' rd-target'; tip = '目标位'; }
    else if (idx === checkIdx) { cls += roundUp ? ' rd-up' : ' rd-down'; tip = '看这位'; }
    else if (idx > checkIdx) { cls += ' rd-zero'; tip = '变 0'; }
    return `<div class="${cls}"><div class="rd-ch">${ch}</div><div class="rd-tip">${tip}</div></div>`;
  }).join('');
  document.getElementById('rl-visual').innerHTML = `
    <div class="rd-row">${digitBoxes}</div>
    <div class="rd-explain ${roundUp ? 'is-up' : 'is-down'}">
      <div><strong>${placeNames[rlPlace]}近似值</strong>：看右边一位数字 <b>${checkDigit}</b> →
      ${roundUp ? `<b>≥ 5，五入！</b>目标位 +1，右边全变 0` : `<b>≤ 4，四舍！</b>目标位不变，右边全变 0`}</div>
      <div class="rd-result">${fmtNum(raw)} ≈ <span>${fmtNum(ans)}</span></div>
      <div class="rd-range">范围：介于 ${fmtNum(low)} 与 ${fmtNum(high)} 之间，更靠近 ${fmtNum(ans)}</div>
    </div>
  `;
}
const EQ_DEMOS = [
  { title: '空格在最前面：□ − 8 072 + 13 098 = 41 362', steps: [
    '步骤 1：把左边的 “+ 13 098” 移到右边，加变减 → □ − 8 072 = 41 362 − 13 098 = 28 264',
    '步骤 2：把左边的 “− 8 072” 移到右边，减变加 → □ = 28 264 + 8 072 = 36 336',
    '验算：36 336 − 8 072 + 13 098 = 28 264 + 13 098 = 41 362 ✓'
  ]},
  { title: '减号后面是空格（最易错！）：47 001 − □ + 5 498 = 32 958', steps: [
    '技巧：先把能相加的两个已知数合并 → 47 001 + 5 498 = 52 499',
    '原式变成：52 499 − □ = 32 958',
    '求减数（大减小）：□ = 52 499 − 32 958 = 19 541 ✓'
  ]},
  { title: '应用题列算式求未知数（UPSR 2019）：原有 90 本，卖了 x 本，剩 54 本', steps: [
    '按故事顺序写算式：原有 − 卖了 = 剩下 → 90 − x = 54',
    '未知数 x 在减号后面，用大数减小数：x = 90 − 54 = 36',
    '验算：90 − 36 = 54 本 ✓'
  ]},
  { title: '倍数陷阱（试卷二 6a）：箱子 P 比箱子 Q「多了 4 倍」', steps: [
    '画模型条：箱子 Q = [ 1 份 ]；比 Q 多 4 倍 → 箱子 P = [ 1 份 ] + [ 4 份 ] = 共 5 份！',
    '1 份（箱子 Q）= 25 205 ÷ 5 = 5 041 把',
    '3 个箱子 Q = 5 041 × 3 = 15 123 把 ✓'
  ]}
];
function showEqDemo(idx, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    playTone(580, 0.06);
  }
  const d = EQ_DEMOS[idx];
  document.getElementById('eq-demo-stage').innerHTML = `
    <div class="demo-title">${d.title}</div>
    <ol class="demo-steps">${d.steps.map(s => `<li>${s}</li>`).join('')}</ol>
  `;
}
function initConceptLab() { renderPvLab(); updateRoundLab(); showEqDemo(0); }
"""

LAB_JS_FRACTIONS = """
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a || 1; }
function setFracLab(n, d) {
  document.getElementById('fl-n').value = n;
  document.getElementById('fl-d').value = d;
  playTone(580, 0.06);
  updateFracLab();
}
function drawPieSvg(d, filled) {
  const cx = 36, cy = 36, r = 30;
  let paths = '';
  for (let i = 0; i < d; i++) {
    const a1 = (i / d) * 2 * Math.PI - Math.PI / 2;
    const a2 = ((i + 1) / d) * 2 * Math.PI - Math.PI / 2;
    const x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
    const x2 = cx + r * Math.cos(a2), y2 = cy + r * Math.sin(a2);
    const large = (a2 - a1) > Math.PI ? 1 : 0;
    const fill = i < filled ? '#2563eb' : '#f1f5f9';
    paths += `<path d="M${cx},${cy} L${x1.toFixed(1)},${y1.toFixed(1)} A${r},${r} 0 ${large},1 ${x2.toFixed(1)},${y2.toFixed(1)} Z" fill="${fill}" stroke="#1e3a8a" stroke-width="1.3"/>`;
  }
  return `<svg viewBox="0 0 72 72" width="68" height="68">${paths}</svg>`;
}
function updateFracLab() {
  const n = Number(document.getElementById('fl-n').value);
  const d = Number(document.getElementById('fl-d').value);
  document.getElementById('fl-n-val').textContent = n;
  document.getElementById('fl-d-val').textContent = d;
  const whole = Math.floor(n / d);
  const rem = n % d;
  const g = gcd(rem, d);
  const sn = rem / g, sd = d / g;
  const totalPies = Math.max(1, Math.ceil(n / d));
  let piesHtml = '';
  for (let i = 0; i < Math.min(totalPies, 6); i++) {
    const filled = Math.max(0, Math.min(d, n - i * d));
    piesHtml += drawPieSvg(d, filled);
  }
  if (totalPies > 6) piesHtml += `<span class="pie-more">…共 ${totalPies} 个圆</span>`;
  document.getElementById('fl-pies').innerHTML = piesHtml;
  let mixedText = rem === 0 ? `${whole}（整数）` : (whole > 0 ? `${whole} 又 ${sn}/${sd}` : `${sn}/${sd}（真分数）`);
  let simpNote = (g > 1 && rem > 0) ? `<span class="simp-note">✨ 已从 ${whole ? whole + ' ' : ''}${rem}/${d} 约简为最简分数！</span>` : '';
  document.getElementById('fl-readout').innerHTML = `
    <div class="ro-row"><span class="ro-k">假分数 / 原分数</span><span class="ro-v big">${n} / ${d}</span></div>
    <div class="ro-row"><span class="ro-k">除法换算</span><span class="ro-v">${n} ÷ ${d} = <b>${whole}</b> 余 <b>${rem}</b></span></div>
    <div class="ro-row"><span class="ro-k">带分数（最简）</span><span class="ro-v big">${mixedText} ${simpNote}</span></div>
    <div class="ro-row"><span class="ro-k">小数近似值</span><span class="ro-v">${(n / d).toFixed(3)}</span></div>
  `;
}
function updateFdpLab(val) {
  const p = Number(val);
  document.getElementById('fdp-range').value = p;
  document.getElementById('fdp-val').textContent = p;
  const grid = document.getElementById('fdp-grid');
  if (!grid.children.length) {
    let cells = '';
    for (let i = 0; i < 100; i++) cells += `<div class="fdp-cell" onclick="updateFdpLab(${i+1})"></div>`;
    grid.innerHTML = cells;
  }
  Array.from(grid.children).forEach((el, idx) => el.classList.toggle('on', idx < p));
  const g = gcd(p, 100);
  const sn = p / g, sd = 100 / g;
  document.getElementById('fdp-cards').innerHTML = `
    <div class="fdp-card"><div class="fdp-lbl">百分比</div><div class="fdp-num">${p}%</div></div>
    <div class="fdp-card"><div class="fdp-lbl">小数</div><div class="fdp-num">${(p/100).toFixed(2).replace(/0$/,'').replace(/\\.$/,'')}</div></div>
    <div class="fdp-card"><div class="fdp-lbl">百分数</div><div class="fdp-num">${p}/100</div></div>
    <div class="fdp-card highlight"><div class="fdp-lbl">最简分数</div><div class="fdp-num">${p === 0 ? '0' : (p === 100 ? '1' : sn + '/' + sd)}</div></div>
  `;
}
const FRAC_DEMOS = [
  { title: '异分母加法：1/6 + 2 3/8 + 4', steps: [
    '步骤 1：找出分母 6 和 8 的最小公倍数 → LCM(6, 8) = 24',
    '步骤 2：通分 → 1/6 = 4/24，3/8 = 9/24',
    '步骤 3：整数加整数（2 + 4 = 6），分数加分数（4/24 + 9/24 = 13/24）→ 6 13/24 ✓'
  ]},
  { title: '分数不够减要借 1：7 1/3 − 2 1/2', steps: [
    '步骤 1：通分至 6 → 7 2/6 − 2 3/6',
    '步骤 2：2/6 不够减 3/6，向整数 7 借 1（1 = 6/6）→ 变成 6 8/6',
    '步骤 3：6 8/6 − 2 3/6 = 4 5/6 ✓'
  ]},
  { title: '整数减带分数：16 − 5 3/8', steps: [
    '步骤 1：从 16 借出 1 化成分数 8/8 → 16 = 15 8/8',
    '步骤 2：15 8/8 − 5 3/8 = 10 5/8 ✓'
  ]},
  { title: '带分数乘整数：2 3/8 × 48', steps: [
    '步骤 1：先把带分数化为假分数 → 2 3/8 = (2×8+3)/8 = 19/8',
    '步骤 2：交叉约分 → 48 ÷ 8 = 6',
    '步骤 3：19 × 6 = 114 ✓'
  ]}
];
function showFracDemo(idx, btn) {
  if (btn) {
    btn.parentElement.querySelectorAll('button').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    playTone(580, 0.06);
  }
  const d = FRAC_DEMOS[idx];
  document.getElementById('frac-demo-stage').innerHTML = `
    <div class="demo-title">${d.title}</div>
    <ol class="demo-steps">${d.steps.map(s => `<li>${s}</li>`).join('')}</ol>
  `;
}
function initConceptLab() { updateFracLab(); updateFdpLab(40); showFracDemo(0); }
"""


from s2_labs import S2_LABS

LAB_REGISTRY = {
    "whole_numbers": (LAB_HTML_WHOLE_NUMBERS, LAB_JS_WHOLE_NUMBERS),
    "fractions_decimals": (LAB_HTML_FRACTIONS, LAB_JS_FRACTIONS),
    **S2_LABS,
}


def build_workbook_html(meta, pages, output_path, edition="student", student_rel_from_teacher=None):
    is_teacher = (edition == "teacher")
    lab_html, lab_js = LAB_REGISTRY.get(meta["lab_type"], (LAB_HTML_WHOLE_NUMBERS, LAB_JS_WHOLE_NUMBERS))

    # Clean meta for student edition (don't even embed drive_source_url or hub_path in student payload)
    clean_meta = dict(meta)
    clean_meta["edition"] = edition
    if not is_teacher:
        clean_meta.pop("drive_source_url", None)
        clean_meta["hub_path"] = "../../student.html"
    else:
        clean_meta["hub_path"] = "../../../index.html"
        clean_meta["student_rel_path"] = student_rel_from_teacher or ""

    payload = json.dumps({"meta": clean_meta, "pages": pages}, ensure_ascii=False)

    edition_tag_zh = "教师授课版" if is_teacher else "学生练习版"
    back_link_html = (
        '<a class="hub-back" href="../../../index.html">← 返回教师中心</a>'
        if is_teacher
        else '<a class="hub-back" href="../../student.html">← 学生练习大厅</a>'
    )
    edition_pill_html = (
        '<span class="edition-pill ed-teacher">👨‍🏫 教师授课版 · 内部使用</span>'
        if is_teacher
        else '<span class="edition-pill ed-student">🎓 学生练习版</span>'
    )
    teacher_btn_html = (
        '<button class="btn btn-teacher" id="btn-teacher" onclick="toggleTeacher()">👨‍🏫 答案解析：开</button>'
        if is_teacher
        else ""
    )
    wb_btn_label = "🖍️ 课堂白板" if is_teacher else "📝 草稿纸"

    teacher_bar_html = f"""
    <div class="teacher-bar">
      <div class="teacher-bar-txt">👨‍🏫 教师授课版 · 可随时切换隐藏/显示答案、使用课堂白板批注，或一键复制「纯净学生版」链接发给学生</div>
      <div style="display:flex;gap:7px;flex-wrap:wrap;">
        <button class="btn btn-xs btn-primary" onclick="fillCurrentPageAnswers()">✨ 一键填入本页答案</button>
        <button class="btn btn-xs btn-soft" onclick="resetCurrentPage()">↺ 清空本页</button>
        <a class="btn btn-xs btn-soft" href="{meta['drive_source_url']}" target="_blank" rel="noopener">📂 打开原版 PPTX</a>
      </div>
    </div>
    """ if is_teacher else ""

    share_modal_html = """
    <div class="modal-backdrop" id="share-modal" onclick="if(event.target===this)closeShareModal()">
      <div class="modal-card">
        <h3>🔗 分享此页（自动区隔学生版与教师版）</h3>
        <p style="font-size:0.86rem;color:var(--muted);margin-bottom:10px;">
          发给学生请务必复制下方<b>纯净学生版链接</b>（不含教师模式与答案按钮）：
        </p>
        <div style="font-size:0.8rem;font-weight:800;color:#065f46;">🎓 发给学生的链接（纯净学生版 · 无法偷看答案）：</div>
        <input class="share-url-box" id="share-student-url" readonly />
        <div style="font-size:0.8rem;font-weight:800;color:var(--teacher);">👨‍🏫 发给同事老师的链接（教师授课版 · 内部使用）：</div>
        <input class="share-url-box" id="share-teacher-url" readonly />
        <div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;">
          <button class="btn btn-soft" onclick="copyShareUrl('share-teacher-url', this)">复制教师版链接</button>
          <button class="btn btn-primary" onclick="copyShareUrl('share-student-url', this)">复制纯净学生版链接</button>
          <button class="btn btn-soft" onclick="closeShareModal()">关闭</button>
        </div>
      </div>
    </div>
    """ if is_teacher else """
    <div class="modal-backdrop" id="share-modal" onclick="if(event.target===this)closeShareModal()">
      <div class="modal-card">
        <h3>🔗 分享本页练习链接</h3>
        <p style="font-size:0.86rem;color:var(--muted);margin-bottom:10px;">
          复制下方链接即可直接回到当前练习页：
        </p>
        <input class="share-url-box" id="share-student-url" readonly />
        <div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;">
          <button class="btn btn-primary" onclick="copyShareUrl('share-student-url', this)">复制链接</button>
          <button class="btn btn-soft" onclick="closeShareModal()">关闭</button>
        </div>
      </div>
    </div>
    """

    teacher_only_js = """
    let teacherMode = true;
    function toggleTeacher(force) {
      teacherMode = typeof force === 'boolean' ? force : !teacherMode;
      document.body.classList.toggle('teacher-mode', teacherMode);
      const btn = document.getElementById('btn-teacher');
      if (btn) btn.textContent = teacherMode ? '👨‍🏫 答案解析：开' : '🙈 答案解析：关（投影提问）';
      playTone(teacherMode ? 620 : 420, 0.07);
    }

    function fillCurrentPageAnswers() {
      const pObj = DATA.pages.find(p => p.page === currentPageNum);
      if (!pObj) return;
      pObj.sections.forEach(s => s.questions.forEach(q => {
        const qid = q.id;
        if (q.type === 'text') document.getElementById('inp-' + qid).value = q.display || q.answers[0];
        else if (q.type === 'number' || q.type === 'decimal') document.getElementById('inp-' + qid).value = q.answer;
        else if (q.type === 'range_number') document.getElementById('inp-' + qid).value = q.exact;
        else if (q.type === 'divrem') {
          document.getElementById(`inp-${qid}-q`).value = q.q;
          document.getElementById(`inp-${qid}-r`).value = q.r;
        }
        else if (q.type === 'fraction') {
          const wEl = document.getElementById(`inp-${qid}-w`);
          if (wEl) wEl.value = q.w || '';
          document.getElementById(`inp-${qid}-n`).value = q.n;
          document.getElementById(`inp-${qid}-d`).value = q.d;
        }
        else if (q.type === 'place_analysis' || q.type === 'value_analysis') {
          q.answers.forEach((a, i) => document.getElementById(`inp-${qid}-${i}`).value = a);
        }
        else if (q.type === 'sequence') {
          q.nodes.filter(n => n.blank).forEach((b, i) => document.getElementById(`inp-${qid}-${i}`).value = b.answer);
        }
        else if (q.type === 'rounding_table') {
          q.rows.forEach((r, ri) => r.answers.forEach((a, ci) => document.getElementById(`inp-${qid}-${ri}-${ci}`).value = a));
        }
        else if (q.type === 'range_set' || q.type === 'custom_digits_order') {
          q.sample.forEach((v, i) => document.getElementById(`inp-${qid}-${i}`).value = v);
        }
        else if (q.type === 'multi_number') {
          q.fields.forEach((f, i) => document.getElementById(`inp-${qid}-${i}`).value = f.answer);
        }
        else if (q.type === 'equation_unknown') {
          selectedChoices[qid] = q.eq_answer;
          document.querySelectorAll(`#eqch-${qid} .choice-btn`).forEach(b => b.classList.toggle('selected', b.textContent === q.eq_answer));
          document.getElementById(`inp-${qid}-val`).value = q.val_answer;
        }
        else if (q.type === 'choice_and_proof') {
          q.fields.forEach((f, i) => document.getElementById(`inp-${qid}-${i}`).value = f.answer);
          selectedChoices[qid] = q.choice_answer;
          document.querySelectorAll(`#cpch-${qid} .choice-btn`).forEach(b => b.classList.toggle('selected', b.textContent === q.choice_answer));
        }
        else if (q.type === 'choice') {
          selectedChoices[qid] = q.answer;
          document.querySelectorAll(`#ch-${qid} .choice-btn`).forEach(b => b.classList.toggle('selected', b.textContent === q.answer));
        }
        else if (q.type === 'order') {
          orderState[qid] = q.answer.map((lbl, idx) => ({ idx, label: lbl }));
          renderOrderSlots(qid);
        }
        else if (q.type === 'classify') {
          classifyState[qid].placed = {};
          q.groups.forEach(g => g.answers.forEach(a => classifyState[qid].placed[a] = g.id));
          document.querySelectorAll(`#cb-${qid} .order-chip`).forEach(b => b.classList.add('used'));
          renderClassifyGroups(qid);
        }
        document.getElementById('fb-' + qid).textContent = '👨‍🏫 教师参考答案已显示';
      }));
      playTone(660, 0.08);
    }

    function resetCurrentPage() {
      const pObj = DATA.pages.find(p => p.page === currentPageNum);
      if (!pObj) return;
      pObj.sections.forEach(s => s.questions.forEach(q => delete solvedMap[q.id]));
      saveProgress();
      renderPageContent(pObj);
    }

    function openShareModal() {
      const hash = currentView === 'lab' ? '#lab' : (currentView === 'report' ? '#report' : `#page=${currentPageNum}`);
      const teacherUrl = location.href.split('#')[0] + hash;
      let studentUrl = teacherUrl;
      try {
        studentUrl = new URL(DATA.meta.student_rel_path, location.href).href.split('#')[0] + hash;
      } catch (e) {}
      document.getElementById('share-student-url').value = studentUrl;
      document.getElementById('share-teacher-url').value = teacherUrl;
      document.getElementById('share-modal').classList.add('open');
    }
    """ if is_teacher else """
    function openShareModal() {
      const hash = currentView === 'lab' ? '#lab' : (currentView === 'report' ? '#report' : `#page=${currentPageNum}`);
      document.getElementById('share-student-url').value = location.href.split('#')[0] + hash;
      document.getElementById('share-modal').classList.add('open');
    }
    """

    body_class = ' class="teacher-mode"' if is_teacher else ""
    storage_suffix = "_teacher_v1" if is_teacher else "_student_v1"

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{meta['grade_zh']}{meta['subject_zh']} · {meta['title_zh']}（{edition_tag_zh}）</title>
  <meta name="description" content="{meta['subtitle']}（{edition_tag_zh}）" />
  <style>
    :root {{
      --accent: {meta['accent']};
      --accent-dark: {meta['accent_dark']};
      --accent-soft: {meta['accent_soft']};
      --paper: #faf9f5;
      --surface: #ffffff;
      --ink: #14212b;
      --muted: #556575;
      --line: #e2e8f0;
      --gold: #d97706;
      --gold-soft: #fffbeb;
      --ok: #059669;
      --ok-soft: #ecfdf5;
      --err: #dc2626;
      --err-soft: #fef2f2;
      --teacher: #4338ca;
      --teacher-soft: #eef2ff;
      --radius: 16px;
      --shadow: 0 6px 24px rgba(15, 23, 42, 0.06);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: "Inter", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", system-ui, sans-serif;
      background: var(--paper);
      color: var(--ink);
      line-height: 1.65;
      padding-bottom: 90px;
      overflow-x: hidden;
    }}

    .topbar {{
      position: sticky; top: 0; z-index: 40;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px);
      border-bottom: 1.5px solid var(--line);
      box-shadow: 0 2px 12px rgba(15, 23, 42, 0.04);
    }}
    .topbar-inner {{ max-width: 1120px; margin: 0 auto; padding: 10px 16px; display: flex; flex-direction: column; gap: 10px; }}
    .topbar-row {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }}
    .brand-wrap {{ display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }}
    .hub-back {{
      text-decoration: none; color: var(--muted); font-weight: 700; font-size: 0.84rem;
      background: #f1f5f9; border: 1px solid var(--line); padding: 6px 11px; border-radius: 10px;
      transition: all .15s;
    }}
    .hub-back:hover {{ background: #e2e8f0; color: var(--ink); }}
    .brand-title h1 {{ font-size: 1.08rem; font-weight: 900; letter-spacing: -0.01em; line-height: 1.25; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .brand-title p {{ font-size: 0.78rem; color: var(--muted); font-weight: 600; }}
    .edition-pill {{
      font-size: 0.72rem; font-weight: 800; padding: 2px 9px; border-radius: 999px; vertical-align: middle;
    }}
    .ed-student {{ background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0; }}
    .ed-teacher {{ background: #4338ca; color: #fff; }}

    .controls {{ display: flex; flex-wrap: wrap; align-items: center; gap: 7px; }}
    .stat-chip {{
      background: var(--gold-soft); border: 1.5px solid #fcd34d; color: #92400e;
      padding: 5px 12px; border-radius: 999px; font-size: 0.82rem; font-weight: 800;
    }}
    .btn {{
      border: 1.5px solid transparent; border-radius: 11px; padding: 7px 13px;
      font-weight: 800; font-size: 0.84rem; cursor: pointer;
      display: inline-flex; align-items: center; gap: 5px; transition: all .14s ease;
      font-family: inherit; text-decoration: none;
    }}
    .btn:active {{ transform: scale(0.97); }}
    .btn-primary {{ background: var(--accent); color: #fff; box-shadow: 0 3px 10px rgba(13,148,136,0.2); }}
    .btn-primary:hover {{ background: var(--accent-dark); }}
    .btn-soft {{ background: #f1f5f9; color: #334155; border-color: var(--line); }}
    .btn-soft:hover {{ background: #e2e8f0; }}
    .btn-soft.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .btn-xs {{ padding: 5px 10px; font-size: 0.78rem; border-radius: 9px; }}
    .btn-teacher {{ background: var(--teacher-soft); color: var(--teacher); border-color: #c7d2fe; }}
    body.teacher-mode .btn-teacher {{ background: var(--teacher); color: #fff; border-color: var(--teacher); }}
    .btn-wb.active {{ background: #e11d48; color: #fff; border-color: #e11d48; }}

    .nav-strip {{ display: flex; flex-direction: column; gap: 7px; }}
    .mode-pills {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
    .page-pills {{ display: flex; flex-wrap: wrap; gap: 5px; }}
    .pg-pill {{
      border: 1.5px solid var(--line); background: #fff; color: #334155;
      padding: 4px 10px; border-radius: 9px; font-size: 0.8rem; font-weight: 800;
      cursor: pointer; transition: all .14s; display: inline-flex; align-items: center; gap: 4px;
    }}
    .pg-pill:hover {{ background: var(--accent-soft); border-color: var(--accent); }}
    .pg-pill.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .pg-pill.done {{ background: var(--ok-soft); border-color: #6ee7b7; color: #065f46; }}
    .pg-pill.done.active {{ background: var(--ok); color: #fff; border-color: var(--ok); }}

    .container {{ max-width: 1120px; margin: 0 auto; padding: 20px 16px 0; }}
    .teacher-bar {{
      display: flex; background: var(--teacher-soft); border: 1.5px solid #c7d2fe;
      border-radius: 14px; padding: 10px 14px; margin-bottom: 16px;
      align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
    }}
    .teacher-bar-txt {{ font-size: 0.85rem; font-weight: 800; color: #312e81; }}

    .lab-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }}
    @media (max-width: 820px) {{ .lab-grid {{ grid-template-columns: 1fr; }} }}
    .lab-card {{ background: var(--surface); border: 1.5px solid var(--line); border-radius: var(--radius); padding: 18px; box-shadow: var(--shadow); }}
    .lab-card-wide {{ grid-column: 1 / -1; }}
    .lab-tag {{ display: inline-block; font-size: 0.72rem; font-weight: 800; background: var(--accent-soft); color: var(--accent-dark); padding: 2px 8px; border-radius: 6px; margin-bottom: 6px; }}
    .lab-card-head h3 {{ font-size: 1.05rem; font-weight: 900; margin-bottom: 4px; }}
    .lab-card-head p {{ font-size: 0.85rem; color: var(--muted); margin-bottom: 14px; }}

    .pv-builder {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-bottom: 12px; }}
    .pv-col {{ background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 8px 4px; text-align: center; }}
    .pv-place {{ font-size: 0.76rem; font-weight: 800; color: var(--accent-dark); margin-bottom: 4px; }}
    .pv-step {{ border: none; background: #e2e8f0; width: 32px; height: 22px; border-radius: 6px; cursor: pointer; font-size: 0.7rem; font-weight: 900; }}
    .pv-step:hover {{ background: var(--accent); color: #fff; }}
    .pv-digit {{ font-size: 1.85rem; font-weight: 900; color: var(--ink); line-height: 1.3; }}
    .pv-val {{ font-size: 0.74rem; font-weight: 700; color: var(--muted); margin-top: 4px; }}

    .lab-presets {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }}
    .lab-readout {{ background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 12px; display: flex; flex-direction: column; gap: 6px; }}
    .ro-row {{ display: flex; align-items: baseline; gap: 10px; font-size: 0.88rem; flex-wrap: wrap; }}
    .ro-k {{ min-width: 72px; font-weight: 800; color: var(--muted); font-size: 0.8rem; }}
    .ro-v {{ font-weight: 700; color: var(--ink); }}
    .ro-v.big {{ font-size: 1.1rem; font-weight: 900; color: var(--accent-dark); }}
    .badge-odd, .badge-even {{ font-size: 0.75rem; padding: 2px 8px; border-radius: 999px; font-weight: 800; margin-left: 6px; }}
    .badge-odd {{ background: #fef3c7; color: #92400e; }}
    .badge-even {{ background: #dbeafe; color: #1e40af; }}

    .round-controls {{ display: flex; flex-direction: column; gap: 10px; margin-bottom: 12px; }}
    .round-controls input {{ font-size: 1.1rem; font-weight: 800; padding: 6px 10px; border: 1.5px solid var(--line); border-radius: 9px; width: 130px; }}
    .round-btns {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .rd-row {{ display: flex; justify-content: center; gap: 8px; margin: 12px 0; }}
    .rd-box {{ width: 54px; padding: 8px 4px; border-radius: 12px; border: 2px solid var(--line); text-align: center; background: #fff; }}
    .rd-ch {{ font-size: 1.6rem; font-weight: 900; }}
    .rd-tip {{ font-size: 0.68rem; font-weight: 800; color: var(--muted); min-height: 15px; }}
    .rd-target {{ border-color: var(--accent); background: var(--accent-soft); }}
    .rd-up {{ border-color: #059669; background: #ecfdf5; }}
    .rd-down {{ border-color: #d97706; background: #fffbeb; }}
    .rd-zero {{ opacity: 0.55; }}
    .rd-explain {{ padding: 12px; border-radius: 12px; border: 1.5px solid var(--line); font-size: 0.88rem; }}
    .rd-explain.is-up {{ background: #ecfdf5; border-color: #6ee7b7; }}
    .rd-explain.is-down {{ background: #fffbeb; border-color: #fcd34d; }}
    .rd-result {{ font-size: 1.2rem; font-weight: 900; margin: 6px 0 2px; }}
    .rd-result span {{ color: var(--accent-dark); font-size: 1.4rem; }}
    .rd-range {{ font-size: 0.8rem; color: var(--muted); }}

    .eq-demo-tabs {{ display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 12px; }}
    .eq-demo-stage {{ background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 14px 16px; }}
    .demo-title {{ font-weight: 900; font-size: 1rem; color: var(--ink); margin-bottom: 8px; }}
    .demo-steps {{ padding-left: 20px; display: flex; flex-direction: column; gap: 6px; font-size: 0.92rem; font-weight: 600; color: #334155; }}

    .frac-sliders {{ display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; font-size: 0.88rem; font-weight: 700; }}
    .frac-sliders input[type=range] {{ width: 100%; accent-color: var(--accent); }}
    .frac-pies {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin: 10px 0 12px; min-height: 70px; }}
    .pie-more {{ font-size: 0.84rem; font-weight: 800; color: var(--muted); }}
    .simp-note {{ display: inline-block; font-size: 0.76rem; background: #ecfdf5; color: #065f46; padding: 2px 8px; border-radius: 6px; margin-left: 6px; }}
    .fdp-stage {{ display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }}
    .fdp-grid {{ display: grid; grid-template-columns: repeat(10, 18px); gap: 2px; background: #e2e8f0; padding: 4px; border-radius: 8px; }}
    .fdp-cell {{ width: 18px; height: 18px; background: #fff; border-radius: 3px; cursor: pointer; transition: background .1s; }}
    .fdp-cell.on {{ background: var(--accent); }}
    .fdp-cards {{ flex: 1; min-width: 180px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }}
    .fdp-card {{ background: #f8fafc; border: 1.5px solid var(--line); border-radius: 10px; padding: 10px; text-align: center; }}
    .fdp-card.highlight {{ background: var(--accent-soft); border-color: var(--accent); }}
    .fdp-lbl {{ font-size: 0.74rem; font-weight: 700; color: var(--muted); }}
    .fdp-num {{ font-size: 1.25rem; font-weight: 900; color: var(--ink); }}

    .page-header-bar {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 14px; padding-bottom: 10px; border-bottom: 2px solid var(--line); }}
    .page-header-bar h2 {{ font-size: 1.22rem; font-weight: 900; }}
    .sec-block {{ background: var(--surface); border: 1.5px solid var(--line); border-radius: var(--radius); padding: 18px; margin-bottom: 18px; box-shadow: var(--shadow); }}
    .sec-head {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 14px; padding-bottom: 10px; border-bottom: 1.5px dashed var(--line); }}
    .sec-title-wrap {{ display: flex; align-items: center; gap: 10px; }}
    .sec-badge {{ background: var(--accent); color: #fff; font-weight: 900; font-size: 0.92rem; min-width: 34px; height: 34px; padding: 0 10px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; }}
    .sec-head h3 {{ font-size: 1.02rem; font-weight: 800; }}
    .skill-tag {{ font-size: 0.76rem; font-weight: 800; color: var(--accent-dark); background: var(--accent-soft); border: 1px solid #cbd5e1; padding: 3px 10px; border-radius: 999px; }}

    .q-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }}
    @media (max-width: 780px) {{ .q-grid {{ grid-template-columns: 1fr; }} }}
    .q-card {{ background: #fdfdfb; border: 1.5px solid var(--line); border-radius: 14px; padding: 14px; display: flex; flex-direction: column; gap: 10px; transition: border-color .15s, background .15s; }}
    .q-card.wide {{ grid-column: 1 / -1; }}
    .q-card.state-ok {{ border-color: #34d399; background: #f0fdf4; }}
    .q-card.state-err {{ border-color: #fca5a5; background: #fef2f2; }}

    .q-top {{ display: flex; align-items: flex-start; gap: 8px; }}
    .q-num {{ background: #e2e8f0; color: #1e293b; font-weight: 900; font-size: 0.78rem; padding: 2px 8px; border-radius: 7px; flex-shrink: 0; margin-top: 2px; }}
    .q-badge {{ background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; font-size: 0.7rem; font-weight: 800; padding: 2px 7px; border-radius: 6px; flex-shrink: 0; margin-top: 2px; }}
    .q-prompt {{ font-size: 0.98rem; font-weight: 600; color: var(--ink); flex: 1; }}
    .sub-note {{ font-size: 0.82rem; color: var(--muted); font-weight: 600; }}
    .ul-digit {{ text-decoration: underline; text-decoration-thickness: 2.5px; text-underline-offset: 3px; color: #b91c1c; font-weight: 900; }}
    .eq-box {{ display: inline-block; min-width: 44px; padding: 0 8px; text-align: center; border: 2px dashed var(--accent); border-radius: 7px; color: var(--accent-dark); font-weight: 900; background: #fff; }}
    .clue-list {{ display: inline-block; margin-top: 6px; font-size: 0.9rem; color: #334155; }}
    .clue-box {{ background: #f8fafc; border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; margin: 8px 0; font-size: 0.9rem; }}
    .card-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; }}
    .num-card {{ background: #fff; border: 1.5px solid #94a3b8; border-radius: 9px; padding: 5px 12px; font-weight: 800; font-size: 0.96rem; box-shadow: 0 2px 0 #cbd5e1; }}
    .seq-banner {{ background: #f1f5f9; border-radius: 9px; padding: 7px 12px; font-weight: 800; margin: 6px 0; text-align: center; }}

    .frac {{ display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; margin: 0 2px; line-height: 1.05; font-size: 0.92em; font-weight: 800; }}
    .frac .fn {{ border-bottom: 1.8px solid currentColor; padding: 0 3px 1px; }}
    .frac .fd {{ padding: 1px 3px 0; }}
    .mfrac {{ display: inline-flex; align-items: center; gap: 2px; vertical-align: middle; }}
    .mfrac .fw {{ font-weight: 900; font-size: 1.05em; }}

    .wb-table {{ width: 100%; border-collapse: collapse; margin: 8px 0; font-size: 0.88rem; background: #fff; }}
    .wb-table th, .wb-table td {{ border: 1.5px solid #cbd5e1; padding: 6px 8px; text-align: center; }}
    .wb-table th {{ background: #f1f5f9; font-weight: 800; }}
    .wb-svg {{ width: 100%; max-width: 460px; height: auto; display: block; margin: 8px 0; }}
    .wb-svg-sm {{ max-width: 260px; }}
    .wb-svg-xs {{ max-width: 220px; }}

    .input-row {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}
    .q-input {{ border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 8px 11px; font-size: 0.98rem; font-weight: 700; color: var(--ink); background: #fff; min-width: 140px; flex: 1; font-family: inherit; }}
    .q-input:focus {{ outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }}
    .q-input-sm {{ width: 78px; min-width: 68px; flex: 0 0 auto; text-align: center; padding: 6px 8px; }}
    .q-unit {{ font-weight: 800; color: var(--muted); font-size: 0.92rem; }}

    .frac-inp-wrap {{ display: inline-flex; align-items: center; gap: 6px; background: #fff; border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 6px 10px; }}
    .frac-whole {{ width: 54px; height: 42px; text-align: center; font-size: 1.08rem; font-weight: 800; border: 1.5px solid #cbd5e1; border-radius: 8px; }}
    .frac-stack {{ display: flex; flex-direction: column; align-items: center; gap: 3px; }}
    .frac-stack input {{ width: 52px; height: 28px; text-align: center; font-size: 0.96rem; font-weight: 800; border: 1.5px solid #cbd5e1; border-radius: 6px; }}
    .frac-bar {{ width: 54px; height: 2px; background: var(--ink); }}

    .choice-row {{ display: flex; flex-wrap: wrap; gap: 7px; }}
    .choice-btn {{ border: 1.5px solid #cbd5e1; background: #fff; color: var(--ink); padding: 7px 13px; border-radius: 10px; font-weight: 800; font-size: 0.88rem; cursor: pointer; }}
    .choice-btn:hover {{ background: var(--accent-soft); border-color: var(--accent); }}
    .choice-btn.selected {{ background: var(--accent); color: #fff; border-color: var(--accent); }}

    .order-bank, .order-slots {{ display: flex; flex-wrap: wrap; gap: 7px; align-items: center; min-height: 40px; }}
    .order-slots {{ background: #fff; border: 1.5px dashed #94a3b8; border-radius: 10px; padding: 7px; }}
    .order-chip {{ border: 1.5px solid #94a3b8; background: #fff; padding: 6px 12px; border-radius: 9px; font-weight: 800; cursor: pointer; font-size: 0.92rem; }}
    .order-chip.used {{ opacity: 0.35; pointer-events: none; }}
    .order-placed {{ background: var(--accent-soft); border-color: var(--accent); color: var(--accent-dark); }}

    .classify-bank {{ display: flex; flex-wrap: wrap; gap: 6px; padding: 10px; background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; }}
    .classify-cols {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-top: 8px; }}
    @media (max-width: 640px) {{ .classify-cols {{ grid-template-columns: 1fr; }} }}
    .classify-box {{ background: #fff; border: 2px dashed #94a3b8; border-radius: 14px; padding: 12px; min-height: 110px; }}
    .classify-box.active-target {{ border-color: var(--accent); background: var(--accent-soft); }}
    .classify-head {{ font-weight: 900; font-size: 0.92rem; margin-bottom: 8px; display: flex; justify-content: space-between; align-items: center; }}
    .classify-items {{ display: flex; flex-wrap: wrap; gap: 6px; }}

    .seq-row {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
    .seq-fixed {{ background: #e2e8f0; padding: 6px 11px; border-radius: 9px; font-weight: 800; font-size: 0.92rem; }}
    .seq-arrow {{ color: var(--muted); font-weight: 900; }}

    .slot-row {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-weight: 700; font-size: 0.9rem; }}
    .rt-table input {{ width: 84px; padding: 5px 6px; text-align: center; border: 1.5px solid #cbd5e1; border-radius: 7px; font-weight: 700; }}
    .rt-table input.cell-ok {{ border-color: #059669; background: #ecfdf5; }}
    .rt-table input.cell-err {{ border-color: #dc2626; background: #fef2f2; }}

    .multi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 8px; }}
    .multi-item {{ display: flex; flex-direction: column; gap: 4px; font-size: 0.84rem; font-weight: 800; }}

    .q-feedback {{ font-size: 0.84rem; font-weight: 800; min-height: 20px; }}
    .q-feedback.ok {{ color: var(--ok); }}
    .q-feedback.err {{ color: var(--err); }}
    .q-feedback.warn {{ color: var(--gold); }}
    .teacher-sol {{
      display: none; background: var(--teacher-soft); border-left: 4px solid var(--teacher);
      padding: 8px 11px; border-radius: 8px; font-size: 0.84rem; color: #312e81; font-weight: 600;
    }}
    body.teacher-mode .teacher-sol, .teacher-sol.revealed {{ display: block; }}

    .page-footer-nav {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 18px; padding-top: 14px; border-top: 1.5px solid var(--line); }}

    .report-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 18px; }}
    @media (max-width: 640px) {{ .report-grid {{ grid-template-columns: 1fr; }} }}
    .kpi-card {{ background: #fff; border: 1.5px solid var(--line); border-radius: 14px; padding: 16px; text-align: center; }}
    .kpi-val {{ font-size: 1.9rem; font-weight: 900; color: var(--accent-dark); }}
    .kpi-lbl {{ font-size: 0.82rem; font-weight: 700; color: var(--muted); }}
    .skill-bar-row {{ display: flex; align-items: center; gap: 10px; margin-bottom: 8px; font-size: 0.86rem; font-weight: 700; }}
    .skill-bar-track {{ flex: 1; height: 10px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }}
    .skill-bar-fill {{ height: 100%; background: var(--accent); border-radius: 999px; transition: width .3s; }}

    .modal-backdrop {{ display: none; position: fixed; inset: 0; z-index: 90; background: rgba(15, 23, 42, 0.55); align-items: center; justify-content: center; padding: 16px; }}
    .modal-backdrop.open {{ display: flex; }}
    .modal-card {{ background: #fff; border-radius: 18px; max-width: 480px; width: 100%; padding: 22px; box-shadow: 0 24px 60px rgba(15,23,42,0.28); }}
    .modal-card h3 {{ font-size: 1.12rem; font-weight: 900; margin-bottom: 6px; }}
    .share-url-box {{ width: 100%; padding: 9px 11px; border: 1.5px solid var(--line); border-radius: 10px; font-size: 0.82rem; font-family: monospace; background: #f8fafc; margin: 8px 0 12px; }}

    #wb-canvas {{ display: none; position: fixed; inset: 0; z-index: 60; cursor: crosshair; touch-action: none; }}
    body.wb-on #wb-canvas {{ display: block; }}
    .wb-toolbar {{ display: none; position: fixed; bottom: 18px; left: 50%; transform: translateX(-50%); z-index: 70; background: #0f172a; color: #fff; padding: 8px 14px; border-radius: 999px; box-shadow: 0 10px 30px rgba(15,23,42,0.35); gap: 8px; align-items: center; }}
    body.wb-on .wb-toolbar {{ display: flex; }}
    .wb-dot {{ width: 22px; height: 22px; border-radius: 50%; border: 2px solid #fff; cursor: pointer; }}
    .wb-dot.active {{ transform: scale(1.22); box-shadow: 0 0 0 2px #38bdf8; }}
  </style>
</head>
<body{body_class}>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="topbar-row">
        <div class="brand-wrap">
          {back_link_html}
          <div class="brand-title">
            <h1>{meta['grade_zh']}{meta['subject_zh']} · {meta['title_zh']} {edition_pill_html}</h1>
            <p>{meta['subtitle']}</p>
          </div>
        </div>
        <div class="controls">
          <span class="stat-chip" id="stat-progress">⭐ 0 / 0 题</span>
          {teacher_btn_html}
          <button class="btn btn-soft btn-wb" id="btn-wb" onclick="toggleWhiteboard()">{wb_btn_label}</button>
          <button class="btn btn-soft" id="btn-sound" onclick="toggleSound()">🔊 音效开</button>
          <button class="btn btn-primary" onclick="openShareModal()">🔗 分享此页</button>
        </div>
      </div>
      <div class="nav-strip">
        <div class="mode-pills" id="mode-pills"></div>
        <div class="page-pills" id="page-pills"></div>
      </div>
    </div>
  </header>

  <main class="container">
    {teacher_bar_html}
    <div id="view-lab" style="display:none;">{lab_html}</div>
    <div id="view-page" style="display:none;"></div>
    <div id="view-report" style="display:none;"></div>
  </main>

  {share_modal_html}

  <canvas id="wb-canvas"></canvas>
  <div class="wb-toolbar">
    <span style="font-size:0.8rem;font-weight:800;">{wb_btn_label}</span>
    <div class="wb-dot active" style="background:#ef4444" onclick="setWbColor('#ef4444',this)"></div>
    <div class="wb-dot" style="background:#2563eb" onclick="setWbColor('#2563eb',this)"></div>
    <div class="wb-dot" style="background:#10b981" onclick="setWbColor('#10b981',this)"></div>
    <div class="wb-dot" style="background:#0f172a" onclick="setWbColor('#0f172a',this)"></div>
    <button class="btn btn-xs btn-soft" onclick="clearWb()">清空画布</button>
    <button class="btn btn-xs btn-primary" onclick="toggleWhiteboard()">完成</button>
  </div>

  <script>
    const DATA = {payload};
    const STORAGE_KEY = 'cwtc_wb_' + DATA.meta.id + '{storage_suffix}';
    let soundOn = true;
    let currentView = 'lab';
    let currentPageNum = DATA.pages[0].page;
    let activeModule = 'all';
    let solvedMap = {{}};
    let audioCtx = null;

    try {{
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
      if (saved && typeof saved === 'object') solvedMap = saved;
    }} catch (e) {{}}

    function saveProgress() {{
      try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(solvedMap)); }} catch (e) {{}}
      updateHeaderStats();
      renderPagePills();
    }}

    function playTone(freq, dur = 0.09, type = 'sine') {{
      if (!soundOn) return;
      try {{
        if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = type;
        osc.frequency.value = freq;
        gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
        osc.connect(gain); gain.connect(audioCtx.destination);
        osc.start(); osc.stop(audioCtx.currentTime + dur);
      }} catch (e) {{}}
    }}
    function playSuccess() {{ playTone(523, 0.09); setTimeout(() => playTone(659, 0.09), 70); setTimeout(() => playTone(784, 0.14), 140); }}
    function playError() {{ playTone(240, 0.14, 'triangle'); }}
    function toggleSound() {{
      soundOn = !soundOn;
      document.getElementById('btn-sound').textContent = soundOn ? '🔊 音效开' : '🔇 音效关';
    }}

    function normNum(s) {{ return String(s || '').replace(/[\\s,，]/g, '').trim(); }}
    function normText(s) {{ return String(s || '').replace(/[\\s,，。、]/g, '').toUpperCase(); }}
    function gcdInt(a, b) {{ a = Math.abs(a); b = Math.abs(b); while (b) {{ [a, b] = [b, a % b]; }} return a || 1; }}

    function getAllQuestions() {{
      const list = [];
      DATA.pages.forEach(p => p.sections.forEach(s => s.questions.forEach(q => list.push({{ ...q, page: p.page, skill: s.skill }}))));
      return list;
    }}

    function updateHeaderStats() {{
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      document.getElementById('stat-progress').textContent = `⭐ ${{done}} / ${{all.length}} 题`;
    }}

    function renderModePills() {{
      const wrap = document.getElementById('mode-pills');
      const modBtns = DATA.meta.modules.map(m => `
        <button class="btn btn-xs btn-soft ${{currentView==='page' && activeModule===m.id ? 'active' : ''}}"
          onclick="selectModule('${{m.id}}')">${{m.label}}</button>
      `).join('');
      wrap.innerHTML = `
        <button class="btn btn-xs btn-soft ${{currentView==='lab' ? 'active' : ''}}" onclick="openLab()">🧪 概念实验室</button>
        ${{modBtns}}
        <button class="btn btn-xs btn-soft ${{currentView==='report' ? 'active' : ''}}" onclick="openReport()">📊 学习报告</button>
      `;
    }}

    function renderPagePills() {{
      const wrap = document.getElementById('page-pills');
      const visiblePages = activeModule === 'all' ? DATA.pages : DATA.pages.filter(p => p.module === activeModule);
      wrap.innerHTML = visiblePages.map(p => {{
        const qs = p.sections.flatMap(s => s.questions);
        const okCnt = qs.filter(q => solvedMap[q.id]?.ok).length;
        const isDone = okCnt === qs.length && qs.length > 0;
        const isAct = currentView === 'page' && currentPageNum === p.page;
        const label = p.title.startsWith('试卷二') ? p.title.split('·')[0].trim() : `第 ${{p.page}} 页`;
        return `<button class="pg-pill ${{isAct ? 'active' : ''}} ${{isDone ? 'done' : ''}}" onclick="openPage(${{p.page}})">
          ${{isDone ? '✓ ' : ''}}${{label}} <span style="opacity:.72;font-size:.72rem;">(${{okCnt}}/${{qs.length}})</span>
        </button>`;
      }}).join('');
    }}

    function selectModule(modId) {{
      activeModule = modId;
      const first = DATA.pages.find(p => p.module === modId);
      if (first) openPage(first.page);
    }}

    function openLab() {{
      currentView = 'lab';
      document.getElementById('view-lab').style.display = 'block';
      document.getElementById('view-page').style.display = 'none';
      document.getElementById('view-report').style.display = 'none';
      renderModePills(); renderPagePills();
      history.replaceState(null, '', '#lab');
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function openReport() {{
      currentView = 'report';
      document.getElementById('view-lab').style.display = 'none';
      document.getElementById('view-page').style.display = 'none';
      document.getElementById('view-report').style.display = 'block';
      renderModePills(); renderPagePills();
      renderReport();
      history.replaceState(null, '', '#report');
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function openPage(pageNum) {{
      const pObj = DATA.pages.find(p => p.page === pageNum) || DATA.pages[0];
      currentView = 'page';
      currentPageNum = pObj.page;
      activeModule = pObj.module;
      document.getElementById('view-lab').style.display = 'none';
      document.getElementById('view-report').style.display = 'none';
      document.getElementById('view-page').style.display = 'block';
      renderModePills(); renderPagePills();
      renderPageContent(pObj);
      history.replaceState(null, '', '#page=' + pObj.page);
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    const orderState = {{}};
    const classifyState = {{}};

    function renderQuestionBody(q) {{
      const qid = q.id;
      if (q.type === 'text' || q.type === 'number' || q.type === 'decimal' || q.type === 'range_number') {{
        const pre = q.prefix ? `<span class="q-unit">${{q.prefix}}</span>` : '';
        const unit = q.unit ? `<span class="q-unit">${{q.unit}}</span>` : '';
        const ph = q.placeholder || (q.type === 'decimal' ? '输入小数...' : '输入答案...');
        return `<div class="input-row">
          ${{pre}}<input class="q-input" id="inp-${{qid}}" placeholder="${{ph}}" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">${{unit}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'choice') {{
        return `<div class="choice-row" id="ch-${{qid}}">
          ${{q.options.map(opt => `<button class="choice-btn" onclick="pickChoice('${{qid}}', '${{opt.replace(/'/g, "\\\\'")}}', this)">${{opt}}</button>`).join('')}}
        </div>`;
      }}
      if (q.type === 'divrem') {{
        return `<div class="input-row">
          <input class="q-input q-input-sm" id="inp-${{qid}}-q" placeholder="商" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
          <span class="q-unit">余</span>
          <input class="q-input q-input-sm" id="inp-${{qid}}-r" placeholder="余数" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'fraction') {{
        const showWhole = q.mode !== 'improper';
        const unit = q.unit ? `<span class="q-unit">${{q.unit}}</span>` : '';
        return `<div class="input-row">
          <div class="frac-inp-wrap">
            ${{showWhole ? `<input class="frac-whole" id="inp-${{qid}}-w" placeholder="整数" title="整数部分（没有可留空）" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">` : ''}}
            <div class="frac-stack">
              <input id="inp-${{qid}}-n" placeholder="分子" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
              <div class="frac-bar"></div>
              <input id="inp-${{qid}}-d" placeholder="分母" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
            </div>
          </div>
          ${{unit}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'place_analysis') {{
        return `<div class="slot-row">
          ${{q.slots.map((sl, i) => `
            <input class="q-input q-input-sm" style="width:48px;min-width:46px;" id="inp-${{qid}}-${{i}}" placeholder="?" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
            <span>${{sl}}${{i < q.slots.length - 1 ? ' +' : ''}}</span>
          `).join('')}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'value_analysis') {{
        return `<div class="slot-row">
          ${{q.answers.map((_, i) => `
            <input class="q-input q-input-sm" style="width:86px;" id="inp-${{qid}}-${{i}}" placeholder="数值" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
            ${{i < q.answers.length - 1 ? '<span>+</span>' : ''}}
          `).join('')}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'order') {{
        orderState[qid] = [];
        return `
          <div class="order-bank" id="ob-${{qid}}">
            ${{q.items.map((it, idx) => `<button class="order-chip" id="oc-${{qid}}-${{idx}}" onclick="orderPick('${{qid}}', ${{idx}}, '${{it}}')">${{it}}</button>`).join('')}}
          </div>
          <div class="order-slots" id="os-${{qid}}"><span style="color:var(--muted);font-size:0.82rem;">按顺序点击上方卡片...</span></div>
          <div class="input-row">
            <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查顺序</button>
            <button class="btn btn-soft btn-xs" onclick="orderReset('${{qid}}')">↺ 重排</button>
          </div>
        `;
      }}
      if (q.type === 'sequence') {{
        let bIdx = 0;
        return `<div class="seq-row">
          ${{q.nodes.map((nd, i) => {{
            const sep = i < q.nodes.length - 1 ? '<span class="seq-arrow">→</span>' : '';
            if (nd.fixed) return `<span class="seq-fixed">${{nd.fixed}}</span>${{sep}}`;
            const html = `<input class="q-input q-input-sm" style="width:94px;" id="inp-${{qid}}-${{bIdx}}" placeholder="填数目" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">${{sep}}`;
            bIdx++;
            return html;
          }}).join('')}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
        </div>`;
      }}
      if (q.type === 'custom_digits_order') {{
        return `<div class="input-row">
          ${{[0,1,2,3].map(i => `<input class="q-input q-input-sm" style="width:96px;" id="inp-${{qid}}-${{i}}" placeholder="第 ${{i+1}} 个">`).join('<span class="seq-arrow">&lt;</span>')}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 验证四个五位数</button>
        </div>`;
      }}
      if (q.type === 'classify') {{
        classifyState[qid] = {{ selectedGroup: q.groups[0].id, placed: {{}} }};
        return `
          <div style="font-size:0.8rem;color:var(--muted);font-weight:700;">💡 先点击下方目标圆圈（高亮），再点击数字卡片即可归类：</div>
          <div class="classify-bank" id="cb-${{qid}}">
            ${{q.items.map(it => `<button class="order-chip" data-item="${{it}}" onclick="classifyPlace('${{qid}}', '${{it}}', this)">${{it}}</button>`).join('')}}
          </div>
          <div class="classify-cols">
            ${{q.groups.map((g, gi) => `
              <div class="classify-box ${{gi===0?'active-target':''}}" id="cbox-${{qid}}-${{g.id}}" onclick="classifySelectGroup('${{qid}}','${{g.id}}')">
                <div class="classify-head"><span>${{g.label}}</span><span style="font-size:0.75rem;color:var(--accent-dark);">点击选中此区</span></div>
                <div class="classify-items" id="citems-${{qid}}-${{g.id}}"></div>
              </div>
            `).join('')}}
          </div>
          <div class="input-row" style="margin-top:8px;">
            <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查分类</button>
            <button class="btn btn-soft btn-xs" onclick="classifyReset('${{qid}}')">↺ 重置</button>
          </div>
        `;
      }}
      if (q.type === 'rounding_table') {{
        return `
          <div style="overflow-x:auto;">
            <table class="wb-table rt-table">
              <tr>${{q.headers.map(h => `<th>${{h}}</th>`).join('')}}</tr>
              ${{q.rows.map((r, ri) => `
                <tr>
                  <td><b>${{r.label}}</b></td>
                  ${{r.answers.map((_, ci) => `<td><input id="inp-${{qid}}-${{ri}}-${{ci}}" placeholder="..."></td>`).join('')}}
                </tr>
              `).join('')}}
            </table>
          </div>
          <div class="input-row"><button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查整张表格</button></div>
        `;
      }}
      if (q.type === 'range_set') {{
        return `<div class="input-row">
          ${{Array.from({{length: q.count}}, (_, i) => `<input class="q-input q-input-sm" style="width:92px;" id="inp-${{qid}}-${{i}}" placeholder="数目 ${{i+1}}">`).join('')}}
          <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查 5 个数目</button>
        </div>`;
      }}
      if (q.type === 'equation_unknown') {{
        return `
          <div style="font-size:0.82rem;font-weight:800;color:var(--muted);">① 选择正确算式：</div>
          <div class="choice-row" id="eqch-${{qid}}">
            ${{q.eq_options.map(opt => `<button class="choice-btn" onclick="selectEqOpt('${{qid}}','${{opt}}',this)">${{opt}}</button>`).join('')}}
          </div>
          <div class="input-row" style="margin-top:4px;">
            <span style="font-size:0.84rem;font-weight:800;">② 未知数的值 =</span>
            <input class="q-input q-input-sm" style="width:100px;" id="inp-${{qid}}-val" placeholder="输入数值" onkeydown="if(event.key==='Enter')checkQ('${{qid}}')">
            <span class="q-unit">${{q.unit || ''}}</span>
            <button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查</button>
          </div>
        `;
      }}
      if (q.type === 'multi_number') {{
        return `<div class="multi-grid">
          ${{q.fields.map((f, i) => `<label class="multi-item">${{f.label}}<input class="q-input" id="inp-${{qid}}-${{i}}" placeholder="输入数目"></label>`).join('')}}
        </div>
        <div class="input-row"><button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 检查全部</button></div>`;
      }}
      if (q.type === 'choice_and_proof') {{
        return `
          <div class="multi-grid">
            ${{q.fields.map((f, i) => `<label class="multi-item">${{f.label}}<input class="q-input" id="inp-${{qid}}-${{i}}" placeholder="输入计算结果"></label>`).join('')}}
          </div>
          <div style="font-size:0.84rem;font-weight:800;margin-top:4px;">${{q.choice_label}}</div>
          <div class="choice-row" id="cpch-${{qid}}">
            ${{q.options.map(opt => `<button class="choice-btn" onclick="selectEqOpt('${{qid}}','${{opt}}',this)">${{opt}}</button>`).join('')}}
          </div>
          <div class="input-row"><button class="btn btn-primary btn-xs" onclick="checkQ('${{qid}}')">✓ 提交证明与结论</button></div>
        `;
      }}
      return '';
    }}

    const WIDE_TYPES = new Set(['order', 'sequence', 'custom_digits_order', 'classify', 'rounding_table', 'range_set', 'multi_number', 'choice_and_proof', 'place_analysis', 'equation_unknown']);

    function renderPageContent(pObj) {{
      const idx = DATA.pages.findIndex(p => p.page === pObj.page);
      const prev = idx > 0 ? DATA.pages[idx - 1] : null;
      const next = idx < DATA.pages.length - 1 ? DATA.pages[idx + 1] : null;

      const secHtml = pObj.sections.map(sec => `
        <section class="sec-block">
          <div class="sec-head">
            <div class="sec-title-wrap">
              <span class="sec-badge">${{sec.code}}</span>
              <h3>${{sec.title}}</h3>
            </div>
            <span class="skill-tag">${{sec.skill}}</span>
          </div>
          <div class="q-grid">
            ${{sec.questions.map(q => {{
              const isWide = WIDE_TYPES.has(q.type) || (q.prompt && (q.prompt.includes('<svg') || q.prompt.includes('<table') || q.prompt.length > 90));
              const solved = solvedMap[q.id]?.ok;
              return `<article class="q-card ${{isWide ? 'wide' : ''}} ${{solved ? 'state-ok' : ''}}" id="card-${{q.id}}">
                <div class="q-top">
                  <span class="q-num">${{q.num}}</span>
                  ${{q.badge ? `<span class="q-badge">${{q.badge}}</span>` : ''}}
                  <div class="q-prompt">${{q.prompt}}</div>
                </div>
                ${{renderQuestionBody(q)}}
                <div class="q-feedback ${{solved ? 'ok' : ''}}" id="fb-${{q.id}}">${{solved ? '✅ 已答对！答案：' + (q.display || q.answer || q.val_answer || '') : ''}}</div>
                <div class="teacher-sol ${{solved ? 'revealed' : ''}}" id="sol-${{q.id}}"><strong>📝 算式与解析：</strong>${{q.solution}}</div>
              </article>`;
            }}).join('')}}
          </div>
        </section>
      `).join('');

      document.getElementById('view-page').innerHTML = `
        <div class="page-header-bar">
          <h2>📖 ${{pObj.title}}</h2>
          <div style="display:flex;gap:7px;">
            <button class="btn btn-xs btn-soft" onclick="openLab()">🧪 回到概念实验室</button>
            <button class="btn btn-xs btn-primary" onclick="openShareModal()">🔗 分享本页</button>
          </div>
        </div>
        ${{secHtml}}
        <div class="page-footer-nav">
          ${{prev ? `<button class="btn btn-soft" onclick="openPage(${{prev.page}})">← 上一页（${{prev.title.split('·')[0].trim()}}）</button>` : `<button class="btn btn-soft" onclick="openLab()">← 概念实验室</button>`}}
          ${{next ? `<button class="btn btn-primary" onclick="openPage(${{next.page}})">下一页（${{next.title.split('·')[0].trim()}}） →</button>` : `<button class="btn btn-primary" onclick="openReport()">查看学习报告 📊 →</button>`}}
        </div>
      `;
    }}

    const selectedChoices = {{}};
    function pickChoice(qid, val, btn) {{
      btn.parentElement.querySelectorAll('.choice-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedChoices[qid] = val;
      checkQ(qid);
    }}
    function selectEqOpt(qid, val, btn) {{
      btn.parentElement.querySelectorAll('.choice-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedChoices[qid] = val;
      playTone(540, 0.05);
    }}

    function orderPick(qid, idx, label) {{
      document.getElementById(`oc-${{qid}}-${{idx}}`).classList.add('used');
      orderState[qid].push({{ idx, label }});
      playTone(540 + orderState[qid].length * 40, 0.05);
      renderOrderSlots(qid);
    }}
    function orderRemove(qid, pos) {{
      const item = orderState[qid].splice(pos, 1)[0];
      document.getElementById(`oc-${{qid}}-${{item.idx}}`).classList.remove('used');
      renderOrderSlots(qid);
    }}
    function orderReset(qid) {{
      orderState[qid] = [];
      document.querySelectorAll(`#ob-${{qid}} .order-chip`).forEach(b => b.classList.remove('used'));
      renderOrderSlots(qid);
    }}
    function renderOrderSlots(qid) {{
      const el = document.getElementById(`os-${{qid}}`);
      if (!orderState[qid].length) {{
        el.innerHTML = '<span style="color:var(--muted);font-size:0.82rem;">按顺序点击上方卡片...</span>';
        return;
      }}
      el.innerHTML = orderState[qid].map((it, pos) =>
        `<button class="order-chip order-placed" onclick="orderRemove('${{qid}}',${{pos}})">${{pos+1}}. ${{it.label}} ×</button>`
      ).join('');
    }}

    function classifySelectGroup(qid, gid) {{
      classifyState[qid].selectedGroup = gid;
      const q = findQ(qid);
      q.groups.forEach(g => {{
        document.getElementById(`cbox-${{qid}}-${{g.id}}`).classList.toggle('active-target', g.id === gid);
      }});
    }}
    function classifyPlace(qid, item, btn) {{
      const st = classifyState[qid];
      st.placed[item] = st.selectedGroup;
      btn.classList.add('used');
      playTone(st.selectedGroup === 'odd' ? 560 : 640, 0.05);
      renderClassifyGroups(qid);
    }}
    function classifyUnplace(qid, item) {{
      delete classifyState[qid].placed[item];
      const btn = document.querySelector(`#cb-${{qid}} [data-item="${{item}}"]`);
      if (btn) btn.classList.remove('used');
      renderClassifyGroups(qid);
    }}
    function classifyReset(qid) {{
      classifyState[qid].placed = {{}};
      document.querySelectorAll(`#cb-${{qid}} .order-chip`).forEach(b => b.classList.remove('used'));
      renderClassifyGroups(qid);
    }}
    function renderClassifyGroups(qid) {{
      const q = findQ(qid);
      q.groups.forEach(g => {{
        const wrap = document.getElementById(`citems-${{qid}}-${{g.id}}`);
        const items = Object.entries(classifyState[qid].placed).filter(([, v]) => v === g.id).map(([k]) => k);
        wrap.innerHTML = items.map(it => `<button class="order-chip order-placed" onclick="event.stopPropagation();classifyUnplace('${{qid}}','${{it}}')">${{it}} ×</button>`).join('');
      }});
    }}

    function findQ(qid) {{
      for (const p of DATA.pages) {{
        for (const s of p.sections) {{
          for (const q of s.questions) if (q.id === qid) return q;
        }}
      }}
      return null;
    }}

    function setQResult(qid, ok, msg, warn = false) {{
      const card = document.getElementById('card-' + qid);
      const fb = document.getElementById('fb-' + qid);
      card.classList.remove('state-ok', 'state-err');
      fb.classList.remove('ok', 'err', 'warn');
      if (ok) {{
        card.classList.add('state-ok');
        fb.classList.add('ok');
        fb.textContent = '✅ ' + msg;
        document.getElementById('sol-' + qid).classList.add('revealed');
        solvedMap[qid] = {{ ok: true, attempts: (solvedMap[qid]?.attempts || 0) + 1 }};
        playSuccess();
        saveProgress();
      }} else {{
        card.classList.add('state-err');
        fb.classList.add(warn ? 'warn' : 'err');
        fb.textContent = (warn ? '💡 ' : '❌ ') + msg;
        solvedMap[qid] = {{ ok: solvedMap[qid]?.ok || false, attempts: (solvedMap[qid]?.attempts || 0) + 1 }};
        playError();
        saveProgress();
      }}
    }}

    function checkQ(qid) {{
      const q = findQ(qid);
      if (!q) return;

      if (q.type === 'text') {{
        const val = normText(document.getElementById('inp-' + qid).value);
        if (!val) return setQResult(qid, false, '请先输入答案！', true);
        const ok = q.answers.some(a => normText(a) === val);
        return setQResult(qid, ok, ok ? `完全正确！（${{q.display || q.answers[0]}}）` : '再仔细检查字词或单位（例如 RM / 令吉）。');
      }}
      if (q.type === 'number') {{
        const raw = normNum(document.getElementById('inp-' + qid).value).replace(/^RM/i, '');
        if (!raw) return setQResult(qid, false, '请先输入数目！', true);
        const ok = raw === normNum(q.answer);
        return setQResult(qid, ok, ok ? `答对了！答案是 ${{q.display || q.answer}}` : '再算一次，注意进位、借位或数位！');
      }}
      if (q.type === 'decimal') {{
        const raw = normNum(document.getElementById('inp-' + qid).value).replace(/%$/, '');
        if (!raw || isNaN(Number(raw))) return setQResult(qid, false, '请输入有效的数字！', true);
        const ok = Math.abs(Number(raw) - Number(q.answer)) < 1e-6;
        return setQResult(qid, ok, ok ? `答对了！答案是 ${{q.display || q.answer}}` : '再检查小数点位置或四舍五入！');
      }}
      if (q.type === 'range_number') {{
        const raw = Number(normNum(document.getElementById('inp-' + qid).value));
        if (!raw) return setQResult(qid, false, '请输入估算数目！', true);
        const ok = raw >= q.min_val && raw <= q.max_val;
        return setQResult(qid, ok, ok ? `估算很合理！（参考答案：${{q.display}}）` : '提示：仔细对比未涂黑部分与涂黑部分（9 000 辆）的面积大小，再估算一次！');
      }}
      if (q.type === 'choice') {{
        const val = selectedChoices[qid];
        const ok = val === q.answer;
        return setQResult(qid, ok, ok ? `正确！${{q.answer}}` : '不对哦，再想想看！');
      }}
      if (q.type === 'divrem') {{
        const qv = normNum(document.getElementById(`inp-${{qid}}-q`).value);
        const rv = normNum(document.getElementById(`inp-${{qid}}-r`).value || '0');
        const ok = qv === q.q && rv === q.r;
        return setQResult(qid, ok, ok ? `正确！${{q.display}}` : '商或余数不对，请再验算（商 × 除数 + 余数 = 被除数）。');
      }}
      if (q.type === 'fraction') {{
        const wEl = document.getElementById(`inp-${{qid}}-w`);
        const w = wEl ? parseInt(normNum(wEl.value) || '0', 10) : 0;
        const n = parseInt(normNum(document.getElementById(`inp-${{qid}}-n`).value), 10);
        const d = parseInt(normNum(document.getElementById(`inp-${{qid}}-d`).value), 10);
        if (isNaN(n) || isNaN(d) || d <= 0) return setQResult(qid, false, '请填写完整的分子和分母！', true);
        const userNum = w * d + n;
        const targetNum = q.w * q.d + q.n;
        if (userNum * q.d !== targetNum * d) return setQResult(qid, false, '分数数值不对哦，请检查通分、借位或约分！');
        if (q.mode === 'improper') {{
          if (!(n === q.n && d === q.d)) return setQResult(qid, false, '数值相等，但请写成最简假分数（分子比分母大且已约简）！', true);
          return setQResult(qid, true, `完全正确！答案是 ${{q.display}}`);
        }} else {{
          if (n >= d) return setQResult(qid, false, '数值相等，但请把假分数化为带分数！', true);
          if (gcdInt(n, d) > 1) return setQResult(qid, false, '数值相等，但请把分数约简为最简分数！', true);
          return setQResult(qid, true, `完全正确！答案是 ${{q.display}}`);
        }}
      }}
      if (q.type === 'place_analysis') {{
        const vals = q.slots.map((_, i) => normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value));
        const ok = vals.every((v, i) => v === q.answers[i]);
        return setQResult(qid, ok, ok ? `完全正确！${{q.display}}` : '检查每个数位上的数字（包括 0）！');
      }}
      if (q.type === 'value_analysis') {{
        const vals = q.answers.map((_, i) => normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value)).sort();
        const exp = [...q.answers].sort();
        const ok = vals.length === exp.length && vals.every((v, i) => v === exp[i]);
        return setQResult(qid, ok, ok ? `完全正确！${{q.display}}` : '检查每个非零数字的数值（万位、千位、百位、十位、个位）！');
      }}
      if (q.type === 'order') {{
        const placed = orderState[qid].map(x => x.label);
        if (placed.length < q.answer.length) return setQResult(qid, false, '请把全部卡片都排入顺序框！', true);
        const ok = placed.every((v, i) => v === q.answer[i]);
        return setQResult(qid, ok, ok ? '排列完全正确！' : '顺序有误，点击上方已排卡片可撤销重排。');
      }}
      if (q.type === 'sequence') {{
        const blanks = q.nodes.filter(n => n.blank);
        const ok = blanks.every((b, i) => normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value) === b.answer);
        return setQResult(qid, ok, ok ? '数列规律找得很准！全部答对！' : '再算一算相邻两个数相差多少？');
      }}
      if (q.type === 'custom_digits_order') {{
        const vals = [0,1,2,3].map(i => normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value));
        if (vals.some(v => v.length !== 5 || v[0] === '0')) return setQResult(qid, false, '每个都必须是 0 不在首位的五位数！', true);
        const sortedDigits = [...q.digits].sort().join('');
        if (vals.some(v => v.split('').sort().join('') !== sortedDigits)) return setQResult(qid, false, `每个数必须刚好用完数字 ${{q.digits.join('、')}} 各一次！`, true);
        const nums = vals.map(Number);
        if (new Set(nums).size < 4) return setQResult(qid, false, '四个五位数不能重复哦！', true);
        const asc = nums[0] < nums[1] && nums[1] < nums[2] && nums[2] < nums[3];
        return setQResult(qid, asc, asc ? '太棒了！四个不同的五位数且按顺序排列正确！' : '四个五位数合法，但没有按从小到大（顺序）排列！');
      }}
      if (q.type === 'classify') {{
        const placed = classifyState[qid].placed;
        if (Object.keys(placed).length < q.items.length) return setQResult(qid, false, `还有 ${{q.items.length - Object.keys(placed).length}} 个数字未分类！`, true);
        const ok = q.groups.every(g => g.answers.every(a => placed[a] === g.id));
        return setQResult(qid, ok, ok ? '全部归类正确！' : '有几个数字放错圆圈啦（看个位数：1,3,5,7,9 是奇数；0,2,4,6,8 是偶数）！');
      }}
      if (q.type === 'rounding_table') {{
        let allOk = true;
        q.rows.forEach((r, ri) => r.answers.forEach((ans, ci) => {{
          const inp = document.getElementById(`inp-${{qid}}-${{ri}}-${{ci}}`);
          const ok = normNum(inp.value) === ans;
          inp.classList.remove('cell-ok', 'cell-err');
          inp.classList.add(ok ? 'cell-ok' : 'cell-err');
          if (!ok) allOk = false;
        }}));
        return setQResult(qid, allOk, allOk ? '12 格近似值全部正确！' : '标红的格子有误，请再检查四舍五入！');
      }}
      if (q.type === 'range_set') {{
        const vals = Array.from({{length: q.count}}, (_, i) => Number(normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value)));
        if (vals.some(v => isNaN(v) || v === 0)) return setQResult(qid, false, `请填满全部 ${{q.count}} 个数目！`, true);
        if (new Set(vals).size < q.count) return setQResult(qid, false, '请写出 5 个不同的数目（不能重复）！', true);
        const ok = vals.every(v => v >= q.min_val && v <= q.max_val);
        return setQResult(qid, ok, ok ? '全部 5 个数目都符合要求！' : '有数目超出近似值范围了，想想最小和最大各是多少？');
      }}
      if (q.type === 'equation_unknown') {{
        const eqPicked = selectedChoices[qid];
        const vRaw = normNum(document.getElementById(`inp-${{qid}}-val`).value);
        if (!eqPicked) return setQResult(qid, false, '请先点选①正确的算式！', true);
        const ok = eqPicked === q.eq_answer && vRaw === q.val_answer;
        return setQResult(qid, ok, ok ? `算式与未知数都正确！（${{q.eq_answer}}，答案 ${{q.val_answer}}）` : (eqPicked !== q.eq_answer ? '①算式选错了，再读一次题目顺序！' : '①算式对了，但②未知数算错了！'));
      }}
      if (q.type === 'multi_number') {{
        const ok = q.fields.every((f, i) => normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value) === normNum(f.answer));
        return setQResult(qid, ok, ok ? '三项计算全部正确！' : '再核对一下每一项的计算步骤！');
      }}
      if (q.type === 'choice_and_proof') {{
        const fieldsOk = q.fields.every((f, i) => Math.abs(Number(normNum(document.getElementById(`inp-${{qid}}-${{i}}`).value)) - Number(f.answer)) < 1e-6);
        const chOk = selectedChoices[qid] === q.choice_answer;
        const ok = fieldsOk && chOk;
        return setQResult(qid, ok, ok ? `证明数据与结论完全正确！（${{q.choice_answer}}）` : (!fieldsOk ? '证明步骤的数值有误，再算一次！' : '数值算对了，但最后结论选错啦！'));
      }}
    }}

    {teacher_only_js}

    function renderReport() {{
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      const pct = all.length ? Math.round((done / all.length) * 100) : 0;
      const bySkill = {{}};
      all.forEach(q => {{
        if (!bySkill[q.skill]) bySkill[q.skill] = {{ total: 0, ok: 0 }};
        bySkill[q.skill].total++;
        if (solvedMap[q.id]?.ok) bySkill[q.skill].ok++;
      }});
      const bars = Object.entries(bySkill).map(([sk, st]) => {{
        const p = Math.round((st.ok / st.total) * 100);
        return `<div class="skill-bar-row">
          <span style="min-width:155px;">${{sk}}</span>
          <div class="skill-bar-track"><div class="skill-bar-fill" style="width:${{p}}%"></div></div>
          <span style="min-width:72px;text-align:right;">${{st.ok}}/${{st.total}} (${{p}}%)</span>
        </div>`;
      }}).join('');
      document.getElementById('view-report').innerHTML = `
        <div class="sec-block">
          <div class="sec-head">
            <div class="sec-title-wrap"><span class="sec-badge">📊</span><h3>${{DATA.meta.title_zh}} · 掌握度报告</h3></div>
            <div style="display:flex;gap:8px;">
              <button class="btn btn-xs btn-primary" onclick="copyReportSummary(this)">📋 复制成绩摘要（发给老师/家长）</button>
              <button class="btn btn-xs btn-soft" onclick="if(confirm('确定重置本单元全部进度吗？')){{solvedMap={{}};saveProgress();renderReport();}}">↺ 重置全部进度</button>
            </div>
          </div>
          <div class="report-grid">
            <div class="kpi-card"><div class="kpi-val">${{done}} / ${{all.length}}</div><div class="kpi-lbl">已掌握题目</div></div>
            <div class="kpi-card"><div class="kpi-val">${{pct}}%</div><div class="kpi-lbl">单元总完成度</div></div>
            <div class="kpi-card"><div class="kpi-val">${{DATA.pages.length}} 页</div><div class="kpi-lbl">完整覆盖练习页数</div></div>
          </div>
          <h4 style="margin-bottom:10px;font-weight:900;">各知识点掌握进度</h4>
          ${{bars}}
        </div>
      `;
    }}

    function copyReportSummary(btn) {{
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      const pct = Math.round((done / all.length) * 100);
      const txt = `【CWTC 互动练习学习报告】\\n科目：${{DATA.meta.grade_zh}}${{DATA.meta.subject_zh}} ${{DATA.meta.title_zh}}\\n已完成：${{done}} / ${{all.length}} 题（${{pct}}%）\\n继续加油！`;
      navigator.clipboard?.writeText(txt);
      btn.textContent = '✓ 已复制！';
      setTimeout(() => btn.textContent = '📋 复制成绩摘要（发给老师/家长）', 1800);
    }}

    function closeShareModal() {{ document.getElementById('share-modal').classList.remove('open'); }}
    function copyShareUrl(id, btn) {{
      const el = document.getElementById(id);
      el.select();
      navigator.clipboard?.writeText(el.value);
      const old = btn.textContent;
      btn.textContent = '✓ 已复制链接！';
      setTimeout(() => btn.textContent = old, 1600);
    }}

    let wbOn = false, wbColor = '#ef4444', wbDrawing = false;
    const wbCanvas = document.getElementById('wb-canvas');
    const wbCtx = wbCanvas.getContext('2d');
    function resizeWb() {{ wbCanvas.width = window.innerWidth; wbCanvas.height = window.innerHeight; }}
    window.addEventListener('resize', resizeWb); resizeWb();
    function toggleWhiteboard() {{
      wbOn = !wbOn;
      document.body.classList.toggle('wb-on', wbOn);
      document.getElementById('btn-wb').classList.toggle('active', wbOn);
    }}
    function setWbColor(c, dot) {{
      wbColor = c;
      document.querySelectorAll('.wb-dot').forEach(d => d.classList.remove('active'));
      dot.classList.add('active');
    }}
    function clearWb() {{ wbCtx.clearRect(0, 0, wbCanvas.width, wbCanvas.height); }}
    function wbPos(e) {{ const t = e.touches ? e.touches[0] : e; return {{ x: t.clientX, y: t.clientY }}; }}
    ['mousedown','touchstart'].forEach(ev => wbCanvas.addEventListener(ev, e => {{
      if (!wbOn) return; wbDrawing = true; const p = wbPos(e);
      wbCtx.beginPath(); wbCtx.moveTo(p.x, p.y); e.preventDefault();
    }}, {{ passive: false }}));
    ['mousemove','touchmove'].forEach(ev => wbCanvas.addEventListener(ev, e => {{
      if (!wbDrawing) return; const p = wbPos(e);
      wbCtx.strokeStyle = wbColor; wbCtx.lineWidth = 3.2; wbCtx.lineCap = 'round';
      wbCtx.lineTo(p.x, p.y); wbCtx.stroke(); e.preventDefault();
    }}, {{ passive: false }}));
    ['mouseup','touchend','mouseleave'].forEach(ev => wbCanvas.addEventListener(ev, () => wbDrawing = false));

    {lab_js}

    function bootFromHash() {{
      const h = location.hash || '';
      const pm = h.match(/page=(\\d+)/);
      if (pm) openPage(Number(pm[1]));
      else if (h.includes('report')) openReport();
      else openLab();
    }}

    initConceptLab();
    updateHeaderStats();
    bootFromHash();
  </script>
</body>
</html>
"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fp:
        fp.write(html)
    print(f"[BUILT {edition.upper():7s}] {output_path} ({os.path.getsize(output_path)/1024:.1f} KB)")


if __name__ == "__main__":
    from data_s4_mm_v1_t1 import TOPIC_1_META, PAGES_T1, verify_t1
    from data_s4_mm_v1_t2 import TOPIC_2_META, PAGES_T2, verify_t2
    verify_t1()
    verify_t2()
    root = "/home/antigravity/cwtc-primary-interactive/lessons"
    # Student Editions (clean, zero teacher mode)
    build_workbook_html(TOPIC_1_META, PAGES_T1, f"{root}/s4/s4-mm-v1-t1-whole-numbers.html", edition="student")
    build_workbook_html(TOPIC_2_META, PAGES_T2, f"{root}/s4/s4-mm-v1-t2-fractions-decimals.html", edition="student")
    # Teacher Editions (separate files with Teacher Mode, answers, whiteboard, Drive link)
    build_workbook_html(
        TOPIC_1_META, PAGES_T1,
        f"{root}/teacher/s4/s4-mm-v1-t1-whole-numbers-teacher.html",
        edition="teacher",
        student_rel_from_teacher="../../s4/s4-mm-v1-t1-whole-numbers.html",
    )
    build_workbook_html(
        TOPIC_2_META, PAGES_T2,
        f"{root}/teacher/s4/s4-mm-v1-t2-fractions-decimals-teacher.html",
        edition="teacher",
        student_rel_from_teacher="../../s4/s4-mm-v1-t2-fractions-decimals.html",
    )
