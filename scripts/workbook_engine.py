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
import importlib
import importlib.util
import json
import os
import re
import sys

_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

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

for _mod_name, _attr_name in (
    ("s2_sc_labs", "S2_SC_LABS"),
    ("s2_bc_labs", "S2_BC_LABS"),
    ("s2_bm_labs", "S2_BM_LABS"),
    ("s2_eng_labs", "S2_ENG_LABS"),
):
    if importlib.util.find_spec(_mod_name) is not None:
        _mod = importlib.import_module(_mod_name)
        LAB_REGISTRY.update(getattr(_mod, _attr_name))

HTML_LANG_MAP = {
    "zh": "zh-CN",
    "ms": "ms-MY",
    "en": "en",
}


def _resolve_sol_label(meta, ui_lang):
    if meta.get("sol_label"):
        return meta["sol_label"]
    if ui_lang == "ms":
        return "📝 Jawapan & Penerangan: "
    if ui_lang == "en":
        return "📝 Explanation: "
    if meta.get("subject") == "MM" or "数学" in str(meta.get("subject_zh", "")):
        return "📝 算式与解析："
    return "📝 答案解析："


def _get_ui_strings(ui_lang, is_teacher, sol_label):
    """Return (server_ui, client_ui) filtered strictly by edition so zero Teacher strings leak into Student HTML."""
    common_client_map = {
        "zh": {
            "sol_label": sol_label,
            "sound_on": "🔊 音效开",
            "sound_off": "🔇 音效关",
            "stat_tpl": "⭐ {done} / {total} 题",
            "tab_lab": "🧪 概念实验室",
            "tab_report": "📊 学习报告",
            "page_tpl": "第 {p} 页",
            "btn_back_lab": "🧪 回到概念实验室",
            "btn_share_page": "🔗 分享本页",
            "btn_prev": "← 上一页",
            "btn_prev_lab": "← 概念实验室",
            "btn_next": "下一页",
            "btn_next_report": "查看学习报告 📊 →",
            "btn_check": "✓ 检查",
            "btn_check_all": "✓ 检查全部",
            "btn_check_order": "✓ 检查顺序",
            "btn_check_classify": "✓ 检查分类",
            "btn_check_table": "✓ 检查整张表格",
            "btn_check_range_set": "✓ 检查 {n} 个数目",
            "btn_check_digits": "✓ 验证四个五位数",
            "btn_check_proof": "✓ 提交证明与结论",
            "btn_check_writing": "✓ 检查并查看参考范文",
            "btn_reset": "↺ 重置",
            "btn_reorder": "↺ 重排",
            "btn_listen": "朗读",
            "ph_answer": "输入答案...",
            "ph_decimal": "输入小数...",
            "ph_number": "输入数目",
            "ph_quotient": "商",
            "ph_rem_sep": "余",
            "ph_remainder": "余数",
            "ph_whole": "整数",
            "ph_whole_title": "整数部分（没有可留空）",
            "ph_num": "分子",
            "ph_den": "分母",
            "ph_value": "数值",
            "ph_seq": "填数目",
            "ph_nth": "第 {i} 个",
            "ph_range_set": "数目 {i}",
            "ph_proof": "输入计算结果",
            "ph_writing": "请在这里输入你的答案...",
            "eq_step1": "① 选择正确算式：",
            "eq_step2": "② 未知数的值 =",
            "order_ph": "按顺序点击上方卡片...",
            "classify_hint": "💡 先点击下方目标分类区（高亮），再点击卡片即可归类：",
            "classify_select_box": "点击选中此区",
            "match_hint": "💡 先点击左侧项目，再点击右侧对应项目完成配对：",
            "wb_hint": "💡 点击空白格（高亮）后，再点击上方词库卡片填入：",
            "shade_counter": "已涂色：{n} / {total}",
            "gw_cues_label": "参考词汇（点击可插入）：",
            "gw_chars": "已输入 {n} 字（至少 {min} 字）",
            "gw_model_label": "✨ 参考范文 / 答案：",
            "solved_with_ans": "✅ 已答对！答案：{ans}",
            "solved_plain": "✅ 已答对！",
            "solved_ok": "完全正确！",
            "ok_text": "完全正确！（{ans}）",
            "ok_num": "答对了！答案是 {ans}",
            "ok_range": "估算很合理！（参考答案：{ans}）",
            "ok_choice": "正确！{ans}",
            "ok_divrem": "正确！{ans}",
            "ok_fraction": "完全正确！答案是 {ans}",
            "ok_place": "完全正确！{ans}",
            "ok_value": "完全正确！{ans}",
            "ok_order": "排列完全正确！",
            "ok_sequence": "数列规律找得很准！全部答对！",
            "ok_digits": "太棒了！四个不同的五位数且按顺序排列正确！",
            "ok_classify": "全部归类正确！",
            "ok_rounding_table": "{n} 格近似值全部正确！",
            "ok_range_set": "全部 {n} 个数目都符合要求！",
            "ok_eq": "算式与未知数都正确！（{eq}，答案 {val}）",
            "ok_multi_number": "全部 {n} 项计算正确！",
            "ok_proof": "证明数据与结论完全正确！（{ans}）",
            "ok_match": "全部配对正确！",
            "ok_wb": "全部填空正确！",
            "ok_ic": "全部选择正确！",
            "ok_mt": "全部 {n} 项作答正确！",
            "ok_dt": "表格全部 {n} 格填写正确！",
            "ok_shade": "涂色完全正确！",
            "ok_ms": "全部多选项都选对啦！",
            "ok_tf": "全部判断正确！",
            "ok_gw": "完成作答！请对照下方参考答案自查并订正。",
            "err_empty_answer": "请先输入答案！",
            "err_empty_num": "请先输入数目！",
            "err_invalid_num": "请输入有效的数字！",
            "err_empty_range": "请输入有效的估算数目！",
            "err_text": "答案还不太对，请再仔细检查字词或拼写！",
            "err_number": "再算一次，注意进位、借位或数位！",
            "err_decimal": "再检查小数点位置、单位或四舍五入！",
            "err_range": "数值不在合理范围内，请再估算一次！",
            "err_choice": "不对哦，再想想看！",
            "err_divrem": "商或余数不对，请再验算（商 × 除数 + 余数 = 被除数）。",
            "err_frac_empty": "请填写完整的分子和分母！",
            "err_frac_val": "分数数值不对哦，请检查通分、借位或约分！",
            "err_frac_improper": "数值相等，但请写成最简假分数（分子比分母大且已约简）！",
            "err_frac_mixed": "数值相等，但请把假分数化为带分数！",
            "err_frac_simp": "数值相等，但请把分数约简为最简分数！",
            "err_place": "检查每个数位上的数字（包括 0）！",
            "err_value": "检查每个数位对应的数值！",
            "err_order_rem": "请把全部卡片都排入顺序框！",
            "err_order": "顺序有误，点击上方已排卡片可撤销重排。",
            "err_sequence": "再算一算相邻两个数相差多少？",
            "err_digits_len": "每个都必须是 0 不在首位的五位数！",
            "err_digits_set": "每个数必须刚好用完数字 {digits} 各一次！",
            "err_digits_dup": "四个五位数不能重复哦！",
            "err_digits_asc": "四个五位数合法，但没有按从小到大（顺序）排列！",
            "err_classify_rem": "还有 {n} 项未分类！",
            "err_classify": "有几项放错分类区啦，请再检查一次！",
            "err_rounding_table": "标红的格子有误，请再检查四舍五入！",
            "err_range_set_empty": "请填满全部 {n} 个有效数目！",
            "err_range_set_dup": "请写出 {n} 个不同的数目（不能重复）！",
            "err_range_set": "有数目超出指定范围了，想想最小和最大各是多少？",
            "err_eq_pick": "请先点选①正确的算式！",
            "err_eq_wrong": "①算式选错了，再读一次题目顺序！",
            "err_eq_val": "①算式对了，但②未知数算错了！",
            "err_multi_number": "再核对一下每一项的计算步骤！",
            "err_proof_fields": "证明步骤的数值有误，再算一次！",
            "err_proof_choice": "数值算对了，但最后结论选错啦！",
            "err_match_rem": "请先完成全部 {n} 组配对！",
            "err_match": "标红的配对有误，请重新检查对应关系！",
            "err_wb_rem": "请把所有空白格都填满！",
            "err_wb": "标红的空格有误，点击该格可撤回重选！",
            "err_ic_rem": "请先为每一个选项组做出选择！",
            "err_ic": "标红的选项有误，请再读一次句子！",
            "err_fill_all": "请填写所有空白项！",
            "err_mt": "标红的输入项有误，请再检查一次！",
            "err_empty_table": "请先在表格中输入答案！",
            "err_dt": "标红的表格格子有误，请再检查一次！",
            "err_shade_empty": "请先点击格子进行涂色！",
            "err_shade": "涂色数量或位置不对，请再检查题目要求！",
            "err_ms_empty": "请至少选择一个选项！",
            "err_ms": "选项还不完整或有误，请仔细核对所有符合条件的答案！",
            "err_tf_rem": "请先完成每一句的判断！",
            "err_tf": "标红的句子判断有误，请再读一次！",
            "err_gw_short": "请至少输入 {n} 个字符再提交！",
            "err_gw_kw": "请尝试在句子中使用关键词：{kw}",
            "copied_link": "✓ 已复制链接！",
            "report_title_suffix": "掌握度报告",
            "report_copy": "📋 复制成绩摘要（发给老师/家长）",
            "report_copied": "✓ 已复制！",
            "report_reset": "↺ 重置全部进度",
            "report_reset_confirm": "确定重置本单元全部进度吗？",
            "kpi_mastered": "已掌握题目",
            "kpi_pct": "单元总完成度",
            "kpi_pages": "完整覆盖练习页数",
            "kpi_page_unit": "页",
            "report_by_skill": "各知识点掌握进度",
            "report_summary_tpl": "【CWTC 互动练习学习报告】\n科目：{grade}{subject} {title}\n已完成：{done} / {total} 题（{pct}%）\n继续加油！",
        },
        "ms": {
            "sol_label": sol_label,
            "sound_on": "🔊 Bunyi: Hidup",
            "sound_off": "🔇 Bunyi: Tutup",
            "stat_tpl": "⭐ {done} / {total} soalan",
            "tab_lab": "🧪 Makmal Konsep",
            "tab_report": "📊 Laporan Prestasi",
            "page_tpl": "Halaman {p}",
            "btn_back_lab": "🧪 Ke Makmal Konsep",
            "btn_share_page": "🔗 Kongsi Halaman",
            "btn_prev": "← Sebelum",
            "btn_prev_lab": "← Makmal Konsep",
            "btn_next": "Seterusnya",
            "btn_next_report": "Lihat Laporan 📊 →",
            "btn_check": "✓ Semak",
            "btn_check_all": "✓ Semak Semua",
            "btn_check_order": "✓ Semak Susunan",
            "btn_check_classify": "✓ Semak Pengelasan",
            "btn_check_table": "✓ Semak Jadual",
            "btn_check_range_set": "✓ Semak {n} Nombor",
            "btn_check_digits": "✓ Semak 4 Nombor",
            "btn_check_proof": "✓ Semak Bukti & Jawapan",
            "btn_check_writing": "✓ Semak & Lihat Contoh Jawapan",
            "btn_reset": "↺ Set Semula",
            "btn_reorder": "↺ Susun Semula",
            "btn_listen": "Dengar",
            "ph_answer": "Taip jawapan...",
            "ph_decimal": "Taip perpuluhan...",
            "ph_number": "Taip nombor",
            "ph_quotient": "Hasil bahagi",
            "ph_rem_sep": "baki",
            "ph_remainder": "Baki",
            "ph_whole": "Bulat",
            "ph_whole_title": "Nombor bulat (kosongkan jika tiada)",
            "ph_num": "Pengangka",
            "ph_den": "Penyebut",
            "ph_value": "Nilai",
            "ph_seq": "Nombor",
            "ph_nth": "Ke-{i}",
            "ph_range_set": "Nombor {i}",
            "ph_proof": "Taip hasil kiraan",
            "ph_writing": "Tulis jawapan anda di sini...",
            "eq_step1": "① Pilih ayat matematik yang betul:",
            "eq_step2": "② Nilai anu =",
            "order_ph": "Klik kad di atas mengikut urutan...",
            "classify_hint": "💡 Klik kumpulan sasaran di bawah (diserlahkan), kemudian klik kad untuk mengelaskannya:",
            "classify_select_box": "Klik untuk pilih",
            "match_hint": "💡 Klik item di kiri, kemudian klik padanan di kanan:",
            "wb_hint": "💡 Klik tempat kosong, kemudian klik perkataan dari bank kata:",
            "shade_counter": "Dilorek: {n} / {total}",
            "gw_cues_label": "Kata kunci panduan (klik untuk masukkan):",
            "gw_chars": "{n} aksara (minimum {min})",
            "gw_model_label": "✨ Contoh Jawapan:",
            "solved_with_ans": "✅ Betul! Jawapan: {ans}",
            "solved_plain": "✅ Betul!",
            "solved_ok": "Jawapan tepat!",
            "ok_text": "Betul! ({ans})",
            "ok_num": "Betul! Jawapannya ialah {ans}",
            "ok_range": "Anggaran tepat! (Jawapan rujukan: {ans})",
            "ok_choice": "Betul! {ans}",
            "ok_divrem": "Betul! {ans}",
            "ok_fraction": "Betul! Jawapannya ialah {ans}",
            "ok_place": "Betul! {ans}",
            "ok_value": "Betul! {ans}",
            "ok_order": "Susunan betul!",
            "ok_sequence": "Pola nombor tepat! Semua betul!",
            "ok_digits": "Syabas! Keempat-empat nombor disusun dengan betul!",
            "ok_classify": "Semua pengelasan betul!",
            "ok_rounding_table": "Semua {n} petak jadual betul!",
            "ok_range_set": "Semua {n} nombor menepati syarat!",
            "ok_eq": "Ayat matematik dan nilai anu betul! ({eq}, {val})",
            "ok_multi_number": "Semua {n} jawapan betul!",
            "ok_proof": "Bukti dan kesimpulan betul! ({ans})",
            "ok_match": "Semua padanan betul!",
            "ok_wb": "Semua tempat kosong betul!",
            "ok_ic": "Semua pilihan betul!",
            "ok_mt": "Semua {n} jawapan betul!",
            "ok_dt": "Semua {n} petak jadual betul!",
            "ok_shade": "Lorekan betul!",
            "ok_ms": "Semua pilihan tepat!",
            "ok_tf": "Semua pernyataan dijawab dengan betul!",
            "ok_gw": "Syabas! Semak jawapan anda dengan contoh jawapan di bawah.",
            "err_empty_answer": "Sila taip jawapan terlebih dahulu!",
            "err_empty_num": "Sila masukkan nombor!",
            "err_invalid_num": "Sila masukkan nombor yang sah!",
            "err_empty_range": "Sila masukkan nombor anggaran yang sah!",
            "err_text": "Kurang tepat. Sila semak ejaan atau perkataan anda!",
            "err_number": "Cuba kira semula dengan teliti!",
            "err_decimal": "Semak titik perpuluhan atau unit sekali lagi!",
            "err_range": "Nilai di luar julat yang sesuai. Cuba lagi!",
            "err_choice": "Kurang tepat, cuba lagi!",
            "err_divrem": "Hasil bahagi atau baki kurang tepat. Cuba semak semula.",
            "err_frac_empty": "Sila isi pengangka dan penyebut!",
            "err_frac_val": "Nilai pecahan kurang tepat. Cuba lagi!",
            "err_frac_improper": "Nilai sama, tetapi sila tulis sebagai pecahan tak wajar termudah!",
            "err_frac_mixed": "Nilai sama, tetapi sila tukar kepada nombor bercampur!",
            "err_frac_simp": "Nilai sama, tetapi sila permudahkan pecahan!",
            "err_place": "Semak digit bagi setiap nilai tempat!",
            "err_value": "Semak nilai bagi setiap digit!",
            "err_order_rem": "Sila susun semua kad ke dalam kotak urutan!",
            "err_order": "Urutan kurang tepat. Klik kad untuk membuang dan menyusun semula.",
            "err_sequence": "Semak beza antara nombor berturutan!",
            "err_digits_len": "Setiap nombor mesti 5 digit dan tidak bermula dengan 0!",
            "err_digits_set": "Setiap nombor mesti guna digit {digits} sekali sahaja!",
            "err_digits_dup": "Keempat-empat nombor mesti berbeza!",
            "err_digits_asc": "Nombor sah, tetapi belum disusun secara menaik!",
            "err_classify_rem": "Masih ada {n} item belum dikelaskan!",
            "err_classify": "Ada item dalam kumpulan yang salah. Cuba semak semula!",
            "err_rounding_table": "Petak berwarna merah kurang tepat. Cuba lagi!",
            "err_range_set_empty": "Sila isi kesemua {n} nombor yang sah!",
            "err_range_set_dup": "Sila tulis {n} nombor yang berbeza!",
            "err_range_set": "Ada nombor di luar julat yang ditetapkan!",
            "err_eq_pick": "Sila pilih ① ayat matematik terlebih dahulu!",
            "err_eq_wrong": "① Ayat matematik kurang tepat. Baca soalan semula!",
            "err_eq_val": "① Ayat matematik betul, tetapi ② nilai anu kurang tepat!",
            "err_multi_number": "Sila semak semula setiap pengiraan!",
            "err_proof_fields": "Nilai pengiraan kurang tepat. Cuba lagi!",
            "err_proof_choice": "Pengiraan betul, tetapi kesimpulan kurang tepat!",
            "err_match_rem": "Sila lengkapkan kesemua {n} padanan!",
            "err_match": "Padanan berwarna merah kurang tepat. Cuba lagi!",
            "err_wb_rem": "Sila isi semua tempat kosong!",
            "err_wb": "Tempat kosong berwarna merah kurang tepat. Klik untuk tukar!",
            "err_ic_rem": "Sila pilih jawapan bagi setiap kumpulan pilihan!",
            "err_ic": "Pilihan berwarna merah kurang tepat. Baca ayat semula!",
            "err_fill_all": "Sila isi semua ruang jawapan!",
            "err_mt": "Ruang berwarna merah kurang tepat. Cuba semak semula!",
            "err_empty_table": "Sila masukkan jawapan dalam jadual!",
            "err_dt": "Petak berwarna merah kurang tepat. Cuba lagi!",
            "err_shade_empty": "Sila klik petak untuk melorek!",
            "err_shade": "Bilangan atau kedudukan lorekan kurang tepat!",
            "err_ms_empty": "Sila pilih sekurang-kurangnya satu pilihan!",
            "err_ms": "Pilihan belum lengkap atau kurang tepat. Cuba semak semula!",
            "err_tf_rem": "Sila jawab semua pernyataan!",
            "err_tf": "Pernyataan berwarna merah kurang tepat. Baca semula!",
            "err_gw_short": "Sila tulis sekurang-kurangnya {n} aksara!",
            "err_gw_kw": "Sila sertakan kata kunci: {kw}",
            "copied_link": "✓ Pautan disalin!",
            "report_title_suffix": "Laporan Penguasaan",
            "report_copy": "📋 Salin Ringkasan Markah",
            "report_copied": "✓ Disalin!",
            "report_reset": "↺ Set Semula",
            "report_reset_confirm": "Tetapkan semula semua kemajuan unit ini?",
            "kpi_mastered": "Soalan Dikuasai",
            "kpi_pct": "Peratusan Siap",
            "kpi_pages": "Jumlah Halaman",
            "kpi_page_unit": "hal.",
            "report_by_skill": "Penguasaan Mengikut Kemahiran",
            "report_summary_tpl": "[Laporan Latihan Interaktif CWTC]\nSubjek: {grade} {subject} {title}\nSiap: {done} / {total} soalan ({pct}%)\nSyabas!",
        },
        "en": {
            "sol_label": sol_label,
            "sound_on": "🔊 Sound: ON",
            "sound_off": "🔇 Sound: OFF",
            "stat_tpl": "⭐ {done} / {total} Qs",
            "tab_lab": "🧪 Concept Lab",
            "tab_report": "📊 Progress Report",
            "page_tpl": "Page {p}",
            "btn_back_lab": "🧪 Concept Lab",
            "btn_share_page": "🔗 Share Page",
            "btn_prev": "← Prev",
            "btn_prev_lab": "← Concept Lab",
            "btn_next": "Next",
            "btn_next_report": "View Report 📊 →",
            "btn_check": "✓ Check",
            "btn_check_all": "✓ Check All",
            "btn_check_order": "✓ Check Order",
            "btn_check_classify": "✓ Check Groups",
            "btn_check_table": "✓ Check Table",
            "btn_check_range_set": "✓ Check {n} Numbers",
            "btn_check_digits": "✓ Check 4 Numbers",
            "btn_check_proof": "✓ Check Proof & Answer",
            "btn_check_writing": "✓ Check & Show Model Answer",
            "btn_reset": "↺ Reset",
            "btn_reorder": "↺ Reorder",
            "btn_listen": "Listen",
            "ph_answer": "Type answer...",
            "ph_decimal": "Type decimal...",
            "ph_number": "Type number",
            "ph_quotient": "Quotient",
            "ph_rem_sep": "R",
            "ph_remainder": "Remainder",
            "ph_whole": "Whole",
            "ph_whole_title": "Whole number (leave blank if none)",
            "ph_num": "Num",
            "ph_den": "Den",
            "ph_value": "Value",
            "ph_seq": "Number",
            "ph_nth": "#{i}",
            "ph_range_set": "Num {i}",
            "ph_proof": "Type result",
            "ph_writing": "Write your answer here...",
            "eq_step1": "① Choose the correct equation:",
            "eq_step2": "② Value of unknown =",
            "order_ph": "Click the cards above in order...",
            "classify_hint": "💡 Click a target group below (highlighted), then click each card to classify it:",
            "classify_select_box": "Click to select",
            "match_hint": "💡 Click an item on the left, then click its match on the right:",
            "wb_hint": "💡 Click a blank, then click a word from the word bank to fill it:",
            "shade_counter": "Shaded: {n} / {total}",
            "gw_cues_label": "Helpful words (click to insert):",
            "gw_chars": "{n} chars (min {min})",
            "gw_model_label": "✨ Model Answer:",
            "solved_with_ans": "✅ Correct! Answer: {ans}",
            "solved_plain": "✅ Correct!",
            "solved_ok": "Correct!",
            "ok_text": "Correct! ({ans})",
            "ok_num": "Correct! The answer is {ans}",
            "ok_range": "Great estimate! (Reference: {ans})",
            "ok_choice": "Correct! {ans}",
            "ok_divrem": "Correct! {ans}",
            "ok_fraction": "Correct! The answer is {ans}",
            "ok_place": "Correct! {ans}",
            "ok_value": "Correct! {ans}",
            "ok_order": "Order is completely correct!",
            "ok_sequence": "Great pattern! All blanks are correct!",
            "ok_digits": "Awesome! Four unique 5-digit numbers in ascending order!",
            "ok_classify": "All items classified correctly!",
            "ok_rounding_table": "All {n} table cells are correct!",
            "ok_range_set": "All {n} numbers are within the target range!",
            "ok_eq": "Equation and unknown value are both correct! ({eq}, {val})",
            "ok_multi_number": "All {n} calculations are correct!",
            "ok_proof": "Proof and conclusion are both correct! ({ans})",
            "ok_match": "All pairs matched correctly!",
            "ok_wb": "All blanks filled correctly!",
            "ok_ic": "All inline choices are correct!",
            "ok_mt": "All {n} answers are correct!",
            "ok_dt": "All {n} table cells are correct!",
            "ok_shade": "Shading is completely correct!",
            "ok_ms": "All correct options selected!",
            "ok_tf": "All statements answered correctly!",
            "ok_gw": "Great effort! Compare your response with the model answer below.",
            "err_empty_answer": "Please enter an answer first!",
            "err_empty_num": "Please enter a number!",
            "err_invalid_num": "Please enter a valid number!",
            "err_empty_range": "Please enter a valid estimate!",
            "err_text": "Not quite right. Please check your spelling or wording!",
            "err_number": "Try calculating again carefully!",
            "err_decimal": "Check the decimal point, unit, or rounding!",
            "err_range": "Value is outside the valid range. Try estimating again!",
            "err_choice": "Not quite right, try again!",
            "err_divrem": "Check your quotient and remainder again.",
            "err_frac_empty": "Please fill in both numerator and denominator!",
            "err_frac_val": "Fraction value is not right. Try again!",
            "err_frac_improper": "Equal value, but write it as a simplified improper fraction!",
            "err_frac_mixed": "Equal value, but convert it to a mixed number!",
            "err_frac_simp": "Equal value, but simplify to lowest terms!",
            "err_place": "Check each place value digit (including 0)!",
            "err_value": "Check the value of each digit!",
            "err_order_rem": "Please place all cards into the order box!",
            "err_order": "Order is not right. Click a placed card to remove and reorder.",
            "err_sequence": "Check the difference between consecutive numbers!",
            "err_digits_len": "Each must be a 5-digit number not starting with 0!",
            "err_digits_set": "Each number must use the digits {digits} once each!",
            "err_digits_dup": "All four numbers must be distinct!",
            "err_digits_asc": "Valid numbers, but not arranged in ascending order!",
            "err_classify_rem": "{n} item(s) still need to be classified!",
            "err_classify": "Some items are in the wrong group. Check again!",
            "err_rounding_table": "Highlighted red cells are incorrect. Try again!",
            "err_range_set_empty": "Please fill all {n} valid numbers!",
            "err_range_set_dup": "Please enter {n} distinct numbers!",
            "err_range_set": "Some numbers are outside the allowed range!",
            "err_eq_pick": "Please select ① the correct equation first!",
            "err_eq_wrong": "① Equation is incorrect. Re-read the problem carefully!",
            "err_eq_val": "① Equation is right, but ② the unknown value is wrong!",
            "err_multi_number": "Please check each calculation again!",
            "err_proof_fields": "Check the calculated values again!",
            "err_proof_choice": "Values are right, but the conclusion choice is wrong!",
            "err_match_rem": "Please complete all {n} pairs!",
            "err_match": "Highlighted red pairs are wrong. Try again!",
            "err_wb_rem": "Please fill in all blanks!",
            "err_wb": "Red blanks are wrong. Click a blank to remove and try again!",
            "err_ic_rem": "Please make a selection for every blank!",
            "err_ic": "Red choices are incorrect. Re-read the sentence!",
            "err_fill_all": "Please fill in all blanks!",
            "err_mt": "Red input fields are wrong. Check again!",
            "err_empty_table": "Please fill in the table first!",
            "err_dt": "Red table cells are incorrect. Try again!",
            "err_shade_empty": "Please click cells to shade first!",
            "err_shade": "Shaded count or position is wrong. Check the question!",
            "err_ms_empty": "Please select at least one option!",
            "err_ms": "Selection is incomplete or incorrect. Check all matching answers!",
            "err_tf_rem": "Please answer every statement!",
            "err_tf": "Red statements are incorrect. Re-read carefully!",
            "err_gw_short": "Please write at least {n} characters before checking!",
            "err_gw_kw": "Try including these key word(s): {kw}",
            "copied_link": "✓ Link copied!",
            "report_title_suffix": "Mastery Report",
            "report_copy": "📋 Copy Score Summary",
            "report_copied": "✓ Copied!",
            "report_reset": "↺ Reset Progress",
            "report_reset_confirm": "Reset all progress for this unit?",
            "kpi_mastered": "Questions Mastered",
            "kpi_pct": "Completion Rate",
            "kpi_pages": "Pages Covered",
            "kpi_page_unit": "pages",
            "report_by_skill": "Mastery by Skill",
            "report_summary_tpl": "[CWTC Interactive Practice Report]\nSubject: {grade} {subject} {title}\nCompleted: {done} / {total} Qs ({pct}%)\nKeep it up!",
        },
    }

    client_ui = dict(common_client_map[ui_lang])

    if ui_lang == "ms":
        server_ui = {
            "edition_tag": "Edisi Guru" if is_teacher else "Edisi Murid",
            "back_link": "← Pusat Guru" if is_teacher else "← Portal Murid",
            "edition_pill": "👨‍🏫 Edisi Guru · Kegunaan Dalaman" if is_teacher else "🎓 Edisi Murid",
            "wb_btn": "🖍️ Papan Putih" if is_teacher else "📝 Kertas Conteng",
            "wb_clear": "Padam",
            "wb_done": "Selesai",
            "sound_on": client_ui["sound_on"],
            "btn_share": "🔗 Kongsi",
            "stat_init": "⭐ 0 / 0 soalan",
            "btn_close": "Tutup",
            "share_student_title": "🔗 Kongsi Pautan Latihan",
            "share_student_desc": "Salin pautan di bawah untuk kembali ke halaman ini:",
            "btn_copy_link": "Salin Pautan",
        }
        if is_teacher:
            teacher_extras = {
                "btn_teacher_on": "👨‍🏫 Jawapan: Hidup",
                "btn_teacher_off": "🙈 Jawapan: Tutup (Mod Kelas)",
                "teacher_filled_fb": "👨‍🏫 Jawapan rujukan guru dipaparkan",
            }
            client_ui.update(teacher_extras)
            server_ui.update({
                **teacher_extras,
                "teacher_bar_txt": "👨‍🏫 Edisi Guru · Togol jawapan, guna papan putih, atau salin pautan Edisi Murid",
                "btn_fill_answers": "✨ Isi Semua Jawapan",
                "btn_reset_page": "↺ Kosongkan Halaman",
                "btn_open_pptx": "📂 Buka Sumber Asal",
                "share_teacher_title": "🔗 Kongsi Halaman (Edisi Murid & Edisi Guru)",
                "share_teacher_desc": "Pastikan anda salin <b>Pautan Edisi Murid</b> di bawah untuk dikongsi kepada murid:",
                "share_student_lbl": "🎓 Pautan untuk Murid (Edisi Murid · Tiada butang jawapan):",
                "share_teacher_lbl": "👨‍🏫 Pautan untuk Guru (Edisi Guru · Kegunaan Dalaman):",
                "btn_copy_teacher": "Salin Pautan Guru",
                "btn_copy_student": "Salin Pautan Murid",
            })
    elif ui_lang == "en":
        server_ui = {
            "edition_tag": "Teacher Edition" if is_teacher else "Student Edition",
            "back_link": "← Teacher Hub" if is_teacher else "← Student Portal",
            "edition_pill": "👨‍🏫 Teacher Edition · Internal" if is_teacher else "🎓 Student Edition",
            "wb_btn": "🖍️ Whiteboard" if is_teacher else "📝 Scratchpad",
            "wb_clear": "Clear",
            "wb_done": "Done",
            "sound_on": client_ui["sound_on"],
            "btn_share": "🔗 Share",
            "stat_init": "⭐ 0 / 0 Qs",
            "btn_close": "Close",
            "share_student_title": "🔗 Share Practice Link",
            "share_student_desc": "Copy the link below to return directly to this practice page:",
            "btn_copy_link": "Copy Link",
        }
        if is_teacher:
            teacher_extras = {
                "btn_teacher_on": "👨‍🏫 Answers: ON",
                "btn_teacher_off": "🙈 Answers: OFF (Quiz Mode)",
                "teacher_filled_fb": "👨‍🏫 Teacher reference answer shown",
            }
            client_ui.update(teacher_extras)
            server_ui.update({
                **teacher_extras,
                "teacher_bar_txt": "👨‍🏫 Teacher Edition · Toggle answers, use whiteboard, or copy the clean Student link",
                "btn_fill_answers": "✨ Fill Page Answers",
                "btn_reset_page": "↺ Reset Page",
                "btn_open_pptx": "📂 Open Source Slides",
                "share_teacher_title": "🔗 Share Page (Student & Teacher Links)",
                "share_teacher_desc": "Always copy the <b>Clean Student Edition Link</b> below when sharing with students:",
                "share_student_lbl": "🎓 Link for Students (Clean Student Edition · No answer controls):",
                "share_teacher_lbl": "👨‍🏫 Link for Teachers (Teacher Edition · Internal use):",
                "btn_copy_teacher": "Copy Teacher Link",
                "btn_copy_student": "Copy Student Link",
            })
    else:  # zh (100% verbatim backward-compatible)
        server_ui = {
            "edition_tag": "教师授课版" if is_teacher else "学生练习版",
            "back_link": "← 返回教师中心" if is_teacher else "← 学生练习大厅",
            "edition_pill": "👨‍🏫 教师授课版 · 内部使用" if is_teacher else "🎓 学生练习版",
            "wb_btn": "🖍️ 课堂白板" if is_teacher else "📝 草稿纸",
            "wb_clear": "清空画布",
            "wb_done": "完成",
            "sound_on": client_ui["sound_on"],
            "btn_share": "🔗 分享此页",
            "stat_init": "⭐ 0 / 0 题",
            "btn_close": "关闭",
            "share_student_title": "🔗 分享本页练习链接",
            "share_student_desc": "复制下方链接即可直接回到当前练习页：",
            "btn_copy_link": "复制链接",
        }
        if is_teacher:
            teacher_extras = {
                "btn_teacher_on": "👨‍🏫 答案解析：开",
                "btn_teacher_off": "🙈 答案解析：关（投影提问）",
                "teacher_filled_fb": "👨‍🏫 教师参考答案已显示",
            }
            client_ui.update(teacher_extras)
            server_ui.update({
                **teacher_extras,
                "teacher_bar_txt": "👨‍🏫 教师授课版 · 可随时切换隐藏/显示答案、使用课堂白板批注，或一键复制「纯净学生版」链接发给学生",
                "btn_fill_answers": "✨ 一键填入本页答案",
                "btn_reset_page": "↺ 清空本页",
                "btn_open_pptx": "📂 打开原版 PPTX",
                "share_teacher_title": "🔗 分享此页（自动区隔学生版与教师版）",
                "share_teacher_desc": "发给学生请务必复制下方<b>纯净学生版链接</b>（不含教师模式与答案按钮）：",
                "share_student_lbl": "🎓 发给学生的链接（纯净学生版 · 无法偷看答案）：",
                "share_teacher_lbl": "👨‍🏫 发给同事老师的链接（教师授课版 · 内部使用）：",
                "btn_copy_teacher": "复制教师版链接",
                "btn_copy_student": "复制纯净学生版链接",
            })

    return server_ui, client_ui


ENGINE_CSS = r"""
    :root {
      --accent: __ACCENT__;
      --accent-dark: __ACCENT_DARK__;
      --accent-soft: __ACCENT_SOFT__;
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
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: "Inter", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", system-ui, sans-serif;
      background: var(--paper);
      color: var(--ink);
      line-height: 1.65;
      padding-bottom: 90px;
      overflow-x: hidden;
    }

    .topbar {
      position: sticky; top: 0; z-index: 40;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px);
      border-bottom: 1.5px solid var(--line);
      box-shadow: 0 2px 12px rgba(15, 23, 42, 0.04);
    }
    .topbar-inner { max-width: 1120px; margin: 0 auto; padding: 10px 16px; display: flex; flex-direction: column; gap: 10px; }
    .topbar-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }
    .brand-wrap { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
    .hub-back {
      text-decoration: none; color: var(--muted); font-weight: 700; font-size: 0.84rem;
      background: #f1f5f9; border: 1px solid var(--line); padding: 6px 11px; border-radius: 10px;
      transition: all .15s;
    }
    .hub-back:hover { background: #e2e8f0; color: var(--ink); }
    .brand-title h1 { font-size: 1.08rem; font-weight: 900; letter-spacing: -0.01em; line-height: 1.25; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .brand-title p { font-size: 0.78rem; color: var(--muted); font-weight: 600; }
    .edition-pill {
      font-size: 0.72rem; font-weight: 800; padding: 2px 9px; border-radius: 999px; vertical-align: middle;
    }
    .ed-student { background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0; }
    .ed-teacher { background: #4338ca; color: #fff; }

    .controls { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; }
    .stat-chip {
      background: var(--gold-soft); border: 1.5px solid #fcd34d; color: #92400e;
      padding: 5px 12px; border-radius: 999px; font-size: 0.82rem; font-weight: 800;
    }
    .btn {
      border: 1.5px solid transparent; border-radius: 11px; padding: 7px 13px;
      font-weight: 800; font-size: 0.84rem; cursor: pointer;
      display: inline-flex; align-items: center; gap: 5px; transition: all .14s ease;
      font-family: inherit; text-decoration: none;
    }
    .btn:active { transform: scale(0.97); }
    .btn-primary { background: var(--accent); color: #fff; box-shadow: 0 3px 10px rgba(13,148,136,0.2); }
    .btn-primary:hover { background: var(--accent-dark); }
    .btn-soft { background: #f1f5f9; color: #334155; border-color: var(--line); }
    .btn-soft:hover { background: #e2e8f0; }
    .btn-soft.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .btn-xs { padding: 5px 10px; font-size: 0.78rem; border-radius: 9px; }
    .btn-teacher { background: var(--teacher-soft); color: var(--teacher); border-color: #c7d2fe; }
    body.teacher-mode .btn-teacher { background: var(--teacher); color: #fff; border-color: var(--teacher); }
    .btn-wb.active { background: #e11d48; color: #fff; border-color: #e11d48; }

    .nav-strip { display: flex; flex-direction: column; gap: 7px; }
    .mode-pills { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
    .page-pills { display: flex; flex-wrap: wrap; gap: 5px; }
    .pg-pill {
      border: 1.5px solid var(--line); background: #fff; color: #334155;
      padding: 4px 10px; border-radius: 9px; font-size: 0.8rem; font-weight: 800;
      cursor: pointer; transition: all .14s; display: inline-flex; align-items: center; gap: 4px;
    }
    .pg-pill:hover { background: var(--accent-soft); border-color: var(--accent); }
    .pg-pill.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .pg-pill.done { background: var(--ok-soft); border-color: #6ee7b7; color: #065f46; }
    .pg-pill.done.active { background: var(--ok); color: #fff; border-color: var(--ok); }

    .container { max-width: 1120px; margin: 0 auto; padding: 20px 16px 0; }
    .teacher-bar {
      display: flex; background: var(--teacher-soft); border: 1.5px solid #c7d2fe;
      border-radius: 14px; padding: 10px 14px; margin-bottom: 16px;
      align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
    }
    .teacher-bar-txt { font-size: 0.85rem; font-weight: 800; color: #312e81; }

    .lab-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }
    @media (max-width: 820px) { .lab-grid { grid-template-columns: 1fr; } }
    .lab-card { background: var(--surface); border: 1.5px solid var(--line); border-radius: var(--radius); padding: 18px; box-shadow: var(--shadow); }
    .lab-card-wide { grid-column: 1 / -1; }
    .lab-tag { display: inline-block; font-size: 0.72rem; font-weight: 800; background: var(--accent-soft); color: var(--accent-dark); padding: 2px 8px; border-radius: 6px; margin-bottom: 6px; }
    .lab-card-head h3 { font-size: 1.05rem; font-weight: 900; margin-bottom: 4px; }
    .lab-card-head p { font-size: 0.85rem; color: var(--muted); margin-bottom: 14px; }

    .pv-builder { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin-bottom: 12px; }
    .pv-col { background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 8px 4px; text-align: center; }
    .pv-place { font-size: 0.76rem; font-weight: 800; color: var(--accent-dark); margin-bottom: 4px; }
    .pv-step { border: none; background: #e2e8f0; width: 32px; height: 22px; border-radius: 6px; cursor: pointer; font-size: 0.7rem; font-weight: 900; }
    .pv-step:hover { background: var(--accent); color: #fff; }
    .pv-digit { font-size: 1.85rem; font-weight: 900; color: var(--ink); line-height: 1.3; }
    .pv-val { font-size: 0.74rem; font-weight: 700; color: var(--muted); margin-top: 4px; }

    .lab-presets { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
    .lab-readout { background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 12px; display: flex; flex-direction: column; gap: 6px; }
    .ro-row { display: flex; align-items: baseline; gap: 10px; font-size: 0.88rem; flex-wrap: wrap; }
    .ro-k { min-width: 72px; font-weight: 800; color: var(--muted); font-size: 0.8rem; }
    .ro-v { font-weight: 700; color: var(--ink); }
    .ro-v.big { font-size: 1.1rem; font-weight: 900; color: var(--accent-dark); }
    .badge-odd, .badge-even { font-size: 0.75rem; padding: 2px 8px; border-radius: 999px; font-weight: 800; margin-left: 6px; }
    .badge-odd { background: #fef3c7; color: #92400e; }
    .badge-even { background: #dbeafe; color: #1e40af; }

    .round-controls { display: flex; flex-direction: column; gap: 10px; margin-bottom: 12px; }
    .round-controls input { font-size: 1.1rem; font-weight: 800; padding: 6px 10px; border: 1.5px solid var(--line); border-radius: 9px; width: 130px; }
    .round-btns { display: flex; flex-wrap: wrap; gap: 6px; }
    .rd-row { display: flex; justify-content: center; gap: 8px; margin: 12px 0; }
    .rd-box { width: 54px; padding: 8px 4px; border-radius: 12px; border: 2px solid var(--line); text-align: center; background: #fff; }
    .rd-ch { font-size: 1.6rem; font-weight: 900; }
    .rd-tip { font-size: 0.68rem; font-weight: 800; color: var(--muted); min-height: 15px; }
    .rd-target { border-color: var(--accent); background: var(--accent-soft); }
    .rd-up { border-color: #059669; background: #ecfdf5; }
    .rd-down { border-color: #d97706; background: #fffbeb; }
    .rd-zero { opacity: 0.55; }
    .rd-explain { padding: 12px; border-radius: 12px; border: 1.5px solid var(--line); font-size: 0.88rem; }
    .rd-explain.is-up { background: #ecfdf5; border-color: #6ee7b7; }
    .rd-explain.is-down { background: #fffbeb; border-color: #fcd34d; }
    .rd-result { font-size: 1.2rem; font-weight: 900; margin: 6px 0 2px; }
    .rd-result span { color: var(--accent-dark); font-size: 1.4rem; }
    .rd-range { font-size: 0.8rem; color: var(--muted); }

    .eq-demo-tabs { display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 12px; }
    .eq-demo-stage { background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; padding: 14px 16px; }
    .demo-title { font-weight: 900; font-size: 1rem; color: var(--ink); margin-bottom: 8px; }
    .demo-steps { padding-left: 20px; display: flex; flex-direction: column; gap: 6px; font-size: 0.92rem; font-weight: 600; color: #334155; }

    .frac-sliders { display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px; font-size: 0.88rem; font-weight: 700; }
    .frac-sliders input[type=range] { width: 100%; accent-color: var(--accent); }
    .frac-pies { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin: 10px 0 12px; min-height: 70px; }
    .pie-more { font-size: 0.84rem; font-weight: 800; color: var(--muted); }
    .simp-note { display: inline-block; font-size: 0.76rem; background: #ecfdf5; color: #065f46; padding: 2px 8px; border-radius: 6px; margin-left: 6px; }
    .fdp-stage { display: flex; gap: 16px; align-items: center; flex-wrap: wrap; }
    .fdp-grid { display: grid; grid-template-columns: repeat(10, 18px); gap: 2px; background: #e2e8f0; padding: 4px; border-radius: 8px; }
    .fdp-cell { width: 18px; height: 18px; background: #fff; border-radius: 3px; cursor: pointer; transition: background .1s; }
    .fdp-cell.on { background: var(--accent); }
    .fdp-cards { flex: 1; min-width: 180px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .fdp-card { background: #f8fafc; border: 1.5px solid var(--line); border-radius: 10px; padding: 10px; text-align: center; }
    .fdp-card.highlight { background: var(--accent-soft); border-color: var(--accent); }
    .fdp-lbl { font-size: 0.74rem; font-weight: 700; color: var(--muted); }
    .fdp-num { font-size: 1.25rem; font-weight: 900; color: var(--ink); }

    .page-header-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 14px; padding-bottom: 10px; border-bottom: 2px solid var(--line); }
    .page-header-bar h2 { font-size: 1.22rem; font-weight: 900; }
    .sec-block { background: var(--surface); border: 1.5px solid var(--line); border-radius: var(--radius); padding: 18px; margin-bottom: 18px; box-shadow: var(--shadow); }
    .sec-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 14px; padding-bottom: 10px; border-bottom: 1.5px dashed var(--line); }
    .sec-title-wrap { display: flex; align-items: center; gap: 10px; }
    .sec-badge { background: var(--accent); color: #fff; font-weight: 900; font-size: 0.92rem; min-width: 34px; height: 34px; padding: 0 10px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; }
    .sec-head h3 { font-size: 1.02rem; font-weight: 800; }
    .skill-tag { font-size: 0.76rem; font-weight: 800; color: var(--accent-dark); background: var(--accent-soft); border: 1px solid #cbd5e1; padding: 3px 10px; border-radius: 999px; }

    .stimulus-box {
      background: #f8fafc; border: 1.5px solid var(--line); border-left: 4px solid var(--accent);
      border-radius: 12px; padding: 14px 16px; margin-bottom: 14px;
      font-size: 0.96rem; line-height: 1.75; color: var(--ink);
    }
    .stimulus-box p + p { margin-top: 8px; }
    .stimulus-box ul, .stimulus-box ol { padding-left: 20px; margin-top: 6px; }
    .stimulus-box blockquote { border-left: 3px solid #cbd5e1; padding-left: 10px; color: var(--muted); margin: 8px 0; }
    .stimulus-box img, .stimulus-box svg { max-width: 100%; height: auto; margin: 8px 0; }

    .q-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
    @media (max-width: 780px) { .q-grid { grid-template-columns: 1fr; } }
    .q-card { background: #fdfdfb; border: 1.5px solid var(--line); border-radius: 14px; padding: 14px; display: flex; flex-direction: column; gap: 10px; transition: border-color .15s, background .15s; }
    .q-card.wide { grid-column: 1 / -1; }
    .q-card.state-ok { border-color: #34d399; background: #f0fdf4; }
    .q-card.state-err { border-color: #fca5a5; background: #fef2f2; }

    .q-top { display: flex; align-items: flex-start; gap: 8px; }
    .q-num { background: #e2e8f0; color: #1e293b; font-weight: 900; font-size: 0.78rem; padding: 2px 8px; border-radius: 7px; flex-shrink: 0; margin-top: 2px; }
    .q-badge { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; font-size: 0.7rem; font-weight: 800; padding: 2px 7px; border-radius: 6px; flex-shrink: 0; margin-top: 2px; }
    .q-prompt { font-size: 0.98rem; font-weight: 600; color: var(--ink); flex: 1; }
    .speak-btn {
      border: 1.5px solid #cbd5e1; background: #fff; color: var(--accent-dark);
      border-radius: 999px; padding: 2px 9px; font-size: 0.78rem; font-weight: 800;
      cursor: pointer; display: inline-flex; align-items: center; gap: 4px;
      vertical-align: middle; flex-shrink: 0; font-family: inherit; transition: all .14s;
    }
    .speak-btn:hover { background: var(--accent-soft); border-color: var(--accent); }
    .speak-btn-sm { padding: 2px 6px; font-size: 0.72rem; margin-left: 2px; }
    body.no-speech .speak-btn { display: none !important; }
    .choice-wrap { display: inline-flex; align-items: center; gap: 3px; }

    .sub-note { font-size: 0.82rem; color: var(--muted); font-weight: 600; }
    .ul-digit { text-decoration: underline; text-decoration-thickness: 2.5px; text-underline-offset: 3px; color: #b91c1c; font-weight: 900; }
    .eq-box { display: inline-block; min-width: 44px; padding: 0 8px; text-align: center; border: 2px dashed var(--accent); border-radius: 7px; color: var(--accent-dark); font-weight: 900; background: #fff; }
    .clue-list { display: inline-block; margin-top: 6px; font-size: 0.9rem; color: #334155; }
    .clue-box { background: #f8fafc; border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; margin: 8px 0; font-size: 0.9rem; }
    .card-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; }
    .num-card { background: #fff; border: 1.5px solid #94a3b8; border-radius: 9px; padding: 5px 12px; font-weight: 800; font-size: 0.96rem; box-shadow: 0 2px 0 #cbd5e1; }
    .seq-banner { background: #f1f5f9; border-radius: 9px; padding: 7px 12px; font-weight: 800; margin: 6px 0; text-align: center; }

    .frac { display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; margin: 0 2px; line-height: 1.05; font-size: 0.92em; font-weight: 800; }
    .frac .fn { border-bottom: 1.8px solid currentColor; padding: 0 3px 1px; }
    .frac .fd { padding: 1px 3px 0; }
    .mfrac { display: inline-flex; align-items: center; gap: 2px; vertical-align: middle; }
    .mfrac .fw { font-weight: 900; font-size: 1.05em; }

    .wb-table { width: 100%; border-collapse: collapse; margin: 8px 0; font-size: 0.88rem; background: #fff; }
    .wb-table th, .wb-table td { border: 1.5px solid #cbd5e1; padding: 6px 8px; text-align: center; }
    .wb-table th { background: #f1f5f9; font-weight: 800; }
    .wb-svg { width: 100%; max-width: 460px; height: auto; display: block; margin: 8px 0; }
    .wb-svg-sm { max-width: 260px; }
    .wb-svg-xs { max-width: 220px; }

    .input-row { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
    .q-input { border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 8px 11px; font-size: 0.98rem; font-weight: 700; color: var(--ink); background: #fff; min-width: 140px; flex: 1; font-family: inherit; }
    .q-input:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
    .q-input.cell-ok { border-color: #059669; background: #ecfdf5; }
    .q-input.cell-err { border-color: #dc2626; background: #fef2f2; }
    .q-input-sm { width: 78px; min-width: 68px; flex: 0 0 auto; text-align: center; padding: 6px 8px; }
    .q-unit { font-weight: 800; color: var(--muted); font-size: 0.92rem; }

    .frac-inp-wrap { display: inline-flex; align-items: center; gap: 6px; background: #fff; border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 6px 10px; }
    .frac-whole { width: 54px; height: 42px; text-align: center; font-size: 1.08rem; font-weight: 800; border: 1.5px solid #cbd5e1; border-radius: 8px; }
    .frac-stack { display: flex; flex-direction: column; align-items: center; gap: 3px; }
    .frac-stack input { width: 52px; height: 28px; text-align: center; font-size: 0.96rem; font-weight: 800; border: 1.5px solid #cbd5e1; border-radius: 6px; }
    .frac-bar { width: 54px; height: 2px; background: var(--ink); }

    .choice-row { display: flex; flex-wrap: wrap; gap: 7px; }
    .choice-btn { border: 1.5px solid #cbd5e1; background: #fff; color: var(--ink); padding: 7px 13px; border-radius: 10px; font-weight: 800; font-size: 0.88rem; cursor: pointer; font-family: inherit; }
    .choice-btn:hover { background: var(--accent-soft); border-color: var(--accent); }
    .choice-btn.selected { background: var(--accent); color: #fff; border-color: var(--accent); }

    .order-bank, .order-slots { display: flex; flex-wrap: wrap; gap: 7px; align-items: center; min-height: 40px; }
    .order-slots { background: #fff; border: 1.5px dashed #94a3b8; border-radius: 10px; padding: 7px; }
    .order-chip { border: 1.5px solid #94a3b8; background: #fff; padding: 6px 12px; border-radius: 9px; font-weight: 800; cursor: pointer; font-size: 0.92rem; font-family: inherit; }
    .order-chip.used { opacity: 0.35; pointer-events: none; }
    .order-placed { background: var(--accent-soft); border-color: var(--accent); color: var(--accent-dark); }

    .classify-bank { display: flex; flex-wrap: wrap; gap: 6px; padding: 10px; background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; }
    .classify-cols { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-top: 8px; }
    .classify-cols.cols-3 { grid-template-columns: repeat(3, 1fr); }
    .classify-cols.cols-4 { grid-template-columns: repeat(4, 1fr); }
    @media (max-width: 900px) { .classify-cols.cols-4 { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 720px) { .classify-cols.cols-3 { grid-template-columns: 1fr; } }
    @media (max-width: 640px) { .classify-cols, .classify-cols.cols-4 { grid-template-columns: 1fr; } }
    .classify-box { background: #fff; border: 2px dashed #94a3b8; border-radius: 14px; padding: 12px; min-height: 110px; cursor: pointer; }
    .classify-box.active-target { border-color: var(--accent); background: var(--accent-soft); }
    .classify-head { font-weight: 900; font-size: 0.92rem; margin-bottom: 8px; display: flex; justify-content: space-between; align-items: center; gap: 6px; }
    .classify-items { display: flex; flex-wrap: wrap; gap: 6px; }

    .seq-row { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
    .seq-fixed { background: #e2e8f0; padding: 6px 11px; border-radius: 9px; font-weight: 800; font-size: 0.92rem; }
    .seq-arrow { color: var(--muted); font-weight: 900; }

    .slot-row { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-weight: 700; font-size: 0.9rem; }
    .rt-table input { width: 84px; padding: 5px 6px; text-align: center; border: 1.5px solid #cbd5e1; border-radius: 7px; font-weight: 700; }
    .rt-table input.cell-ok { border-color: #059669; background: #ecfdf5; }
    .rt-table input.cell-err { border-color: #dc2626; background: #fef2f2; }

    .multi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 8px; }
    .multi-item { display: flex; flex-direction: column; gap: 4px; font-size: 0.84rem; font-weight: 800; }
    .mt-input-wrap { display: flex; align-items: center; gap: 6px; }

    /* New Engine v2 Question Types */
    .q-subhint { font-size: 0.8rem; color: var(--muted); font-weight: 700; }
    .match-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
    @media (max-width: 600px) { .match-grid { grid-template-columns: 1fr; } }
    .match-col { display: flex; flex-direction: column; gap: 8px; }
    .match-item {
      border: 1.5px solid #cbd5e1; background: #fff; color: var(--ink);
      border-radius: 11px; padding: 9px 12px; text-align: left;
      font-size: 0.9rem; font-weight: 700; cursor: pointer;
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      font-family: inherit; transition: all .14s;
    }
    .match-item:hover { border-color: var(--accent); background: var(--accent-soft); }
    .match-item.active-pick { border-color: var(--accent); background: var(--accent-soft); box-shadow: 0 0 0 3px var(--accent-soft); }
    .match-item.paired { border-color: #64748b; background: #f8fafc; }
    .match-item.match-ok { border-color: #059669; background: #ecfdf5; }
    .match-item.match-err { border-color: #dc2626; background: #fef2f2; }
    .match-badge {
      min-width: 24px; height: 24px; border-radius: 999px; font-size: 0.76rem; font-weight: 900;
      display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
      color: #fff; background: transparent;
    }
    .match-badge:empty { display: none; }
    .mp-0 { background: #0d9488; } .mp-1 { background: #2563eb; }
    .mp-2 { background: #d97706; } .mp-3 { background: #7c3aed; }
    .mp-4 { background: #db2777; } .mp-5 { background: #059669; }
    .mp-6 { background: #ea580c; } .mp-7 { background: #4f46e5; }

    .wb-bank { display: flex; flex-wrap: wrap; gap: 7px; padding: 10px; background: #f8fafc; border: 1.5px solid var(--line); border-radius: 12px; }
    .wb-chip { border: 1.5px solid #94a3b8; background: #fff; color: var(--ink); padding: 5px 12px; border-radius: 9px; font-weight: 800; font-size: 0.9rem; cursor: pointer; font-family: inherit; transition: all .14s; }
    .wb-chip:hover { border-color: var(--accent); background: var(--accent-soft); }
    .wb-chip.used { opacity: 0.35; pointer-events: none; }
    .wb-items { display: flex; flex-direction: column; gap: 8px; }
    .wb-item-row, .wb-passage { font-size: 0.95rem; font-weight: 600; line-height: 2.1; }
    .wb-blank {
      display: inline-flex; align-items: center; justify-content: center;
      min-width: 68px; padding: 1px 10px; margin: 0 3px;
      border: 2px dashed #94a3b8; border-radius: 8px; background: #fff;
      font-weight: 800; font-size: 0.9rem; color: var(--muted); cursor: pointer;
      font-family: inherit; vertical-align: baseline; transition: all .14s;
    }
    .wb-blank.active-blank { border-color: var(--accent); background: var(--accent-soft); box-shadow: 0 0 0 2px var(--accent-soft); }
    .wb-blank.filled { border-style: solid; border-color: var(--accent); background: var(--accent-soft); color: var(--accent-dark); }
    .wb-blank.blank-ok { border-color: #059669; background: #ecfdf5; color: #065f46; }
    .wb-blank.blank-err { border-color: #dc2626; background: #fef2f2; color: #991b1b; }

    .ic-passage { font-size: 0.96rem; font-weight: 600; line-height: 2.2; }
    .ic-group {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 4px;
      background: #f1f5f9; border: 1.5px solid #cbd5e1; border-radius: 10px;
      padding: 2px 5px; margin: 0 4px; vertical-align: middle;
    }
    .ic-group.ic-ok { border-color: #059669; background: #ecfdf5; }
    .ic-group.ic-err { border-color: #dc2626; background: #fef2f2; }
    .ic-pill {
      border: 1.5px solid transparent; background: #fff; color: var(--ink);
      border-radius: 7px; padding: 2px 9px; font-size: 0.86rem; font-weight: 800;
      cursor: pointer; font-family: inherit; transition: all .12s;
    }
    .ic-pill:hover { border-color: var(--accent); background: var(--accent-soft); }
    .ic-pill.selected { background: var(--accent); color: #fff; border-color: var(--accent); }

    .dt-table .dt-fixed { background: #f8fafc; font-weight: 700; }
    .dt-cell-wrap { display: inline-flex; align-items: center; justify-content: center; gap: 4px; }
    .dt-table input { min-width: 74px; max-width: 150px; width: 100%; padding: 5px 7px; text-align: center; font-size: 0.88rem; }

    .sg-wrap { display: flex; flex-direction: column; gap: 10px; align-items: flex-start; }
    .sg-counter { font-size: 0.84rem; font-weight: 800; color: var(--accent-dark); background: var(--accent-soft); padding: 3px 10px; border-radius: 999px; }
    .sg-grid { display: grid; grid-template-columns: repeat(var(--sg-cols, 4), minmax(38px, 56px)); gap: 5px; }
    .sg-strip { display: flex; width: 100%; max-width: 440px; border: 2px solid #334155; border-radius: 10px; overflow: hidden; }
    .sg-cell {
      min-height: 44px; border: 2px solid #475569; border-radius: 8px;
      background: #f8fafc; color: var(--ink); font-weight: 800; font-size: 0.86rem;
      cursor: pointer; display: flex; align-items: center; justify-content: center;
      font-family: inherit; transition: background .14s, color .14s;
    }
    .sg-strip .sg-strip-cell { flex: 1; border: none; border-right: 2px solid #334155; border-radius: 0; min-height: 48px; }
    .sg-strip .sg-strip-cell:last-child { border-right: none; }
    .sg-cell:hover { background: var(--accent-soft); }
    .sg-cell.shaded { background: var(--accent); color: #fff; border-color: var(--accent-dark); }
    .sg-pie-svg { display: block; width: 210px; height: 210px; }
    .sg-slice { fill: #f1f5f9; stroke: #334155; stroke-width: 2; cursor: pointer; transition: fill .14s; }
    .sg-slice:hover { fill: var(--accent-soft); }
    .sg-slice.shaded { fill: var(--accent); }

    .ms-btn { display: inline-flex; align-items: center; gap: 6px; }
    .ms-check { font-size: 0.96rem; line-height: 1; }

    .tf-table { display: flex; flex-direction: column; gap: 7px; }
    .tf-row {
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      padding: 8px 12px; background: #fff; border: 1.5px solid var(--line); border-radius: 11px;
      transition: border-color .14s, background .14s;
    }
    .tf-row.tf-row-ok { border-color: #059669; background: #ecfdf5; }
    .tf-row.tf-row-err { border-color: #dc2626; background: #fef2f2; }
    .tf-text { flex: 1; font-size: 0.92rem; font-weight: 600; }
    .tf-btns { display: inline-flex; gap: 6px; flex-shrink: 0; }
    .tf-btn {
      border: 1.5px solid #cbd5e1; background: #f8fafc; color: var(--ink);
      padding: 5px 12px; border-radius: 9px; font-weight: 800; font-size: 0.84rem;
      cursor: pointer; font-family: inherit; transition: all .12s;
    }
    .tf-btn:hover { border-color: var(--accent); background: var(--accent-soft); }
    .tf-btn.selected { background: var(--accent); color: #fff; border-color: var(--accent); }

    .gw-scaffold { background: #f8fafc; border: 1px dashed #94a3b8; border-radius: 10px; padding: 8px 11px; font-size: 0.88rem; color: #334155; }
    .gw-cues { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
    .gw-cue-chip {
      border: 1.5px solid #cbd5e1; background: #fff; color: var(--accent-dark);
      padding: 3px 10px; border-radius: 999px; font-size: 0.82rem; font-weight: 800;
      cursor: pointer; font-family: inherit;
    }
    .gw-cue-chip:hover { background: var(--accent-soft); border-color: var(--accent); }
    .q-textarea {
      width: 100%; border: 1.5px solid #cbd5e1; border-radius: 11px; padding: 10px 12px;
      font-size: 0.95rem; font-weight: 600; font-family: inherit; color: var(--ink);
      background: #fff; resize: vertical; min-height: 82px; line-height: 1.6;
    }
    .q-textarea:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
    .gw-meta { font-size: 0.78rem; font-weight: 700; color: var(--muted); }
    .gw-model {
      display: none; background: #f0fdf4; border-left: 4px solid var(--ok);
      padding: 10px 12px; border-radius: 8px; font-size: 0.88rem; color: #065f46;
    }
    .gw-model.revealed, body.teacher-mode .gw-model { display: block; }
    .gw-model-body { margin-top: 4px; color: var(--ink); font-weight: 600; }

    .q-feedback { font-size: 0.84rem; font-weight: 800; min-height: 20px; }
    .q-feedback.ok { color: var(--ok); }
    .q-feedback.err { color: var(--err); }
    .q-feedback.warn { color: var(--gold); }
    .teacher-sol {
      display: none; background: var(--teacher-soft); border-left: 4px solid var(--teacher);
      padding: 8px 11px; border-radius: 8px; font-size: 0.84rem; color: #312e81; font-weight: 600;
    }
    body.teacher-mode .teacher-sol, .teacher-sol.revealed { display: block; }

    .page-footer-nav { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 18px; padding-top: 14px; border-top: 1.5px solid var(--line); }

    .report-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 18px; }
    @media (max-width: 640px) { .report-grid { grid-template-columns: 1fr; } }
    .kpi-card { background: #fff; border: 1.5px solid var(--line); border-radius: 14px; padding: 16px; text-align: center; }
    .kpi-val { font-size: 1.9rem; font-weight: 900; color: var(--accent-dark); }
    .kpi-lbl { font-size: 0.82rem; font-weight: 700; color: var(--muted); }
    .skill-bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; font-size: 0.86rem; font-weight: 700; }
    .skill-bar-track { flex: 1; height: 10px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
    .skill-bar-fill { height: 100%; background: var(--accent); border-radius: 999px; transition: width .3s; }

    .modal-backdrop { display: none; position: fixed; inset: 0; z-index: 90; background: rgba(15, 23, 42, 0.55); align-items: center; justify-content: center; padding: 16px; }
    .modal-backdrop.open { display: flex; }
    .modal-card { background: #fff; border-radius: 18px; max-width: 480px; width: 100%; padding: 22px; box-shadow: 0 24px 60px rgba(15,23,42,0.28); }
    .modal-card h3 { font-size: 1.12rem; font-weight: 900; margin-bottom: 6px; }
    .share-url-box { width: 100%; padding: 9px 11px; border: 1.5px solid var(--line); border-radius: 10px; font-size: 0.82rem; font-family: monospace; background: #f8fafc; margin: 8px 0 12px; }

    #wb-canvas { display: none; position: fixed; inset: 0; z-index: 60; cursor: crosshair; touch-action: none; }
    body.wb-on #wb-canvas { display: block; }
    .wb-toolbar { display: none; position: fixed; bottom: 18px; left: 50%; transform: translateX(-50%); z-index: 70; background: #0f172a; color: #fff; padding: 8px 14px; border-radius: 999px; box-shadow: 0 10px 30px rgba(15,23,42,0.35); gap: 8px; align-items: center; }
    body.wb-on .wb-toolbar { display: flex; }
    .wb-dot { width: 22px; height: 22px; border-radius: 50%; border: 2px solid #fff; cursor: pointer; }
    .wb-dot.active { transform: scale(1.22); box-shadow: 0 0 0 2px #38bdf8; }
"""


ENGINE_JS_TEMPLATE = r"""
    const DATA = __PAYLOAD__;
    const UI = __UI_JSON__;
    const STORAGE_KEY = 'cwtc_wb_' + DATA.meta.id + '__STORAGE_SUFFIX__';
    let soundOn = true;
    let currentView = 'lab';
    let currentPageNum = DATA.pages[0].page;
    let activeModule = 'all';
    let solvedMap = {};
    let audioCtx = null;

    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
      if (saved && typeof saved === 'object') solvedMap = saved;
    } catch (e) {}

    function saveProgress() {
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify(solvedMap)); } catch (e) {}
      updateHeaderStats();
      renderPagePills();
    }

    function playTone(freq, dur = 0.09, type = 'sine') {
      if (!soundOn) return;
      try {
        if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = type;
        osc.frequency.value = freq;
        gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
        osc.connect(gain); gain.connect(audioCtx.destination);
        osc.start(); osc.stop(audioCtx.currentTime + dur);
      } catch (e) {}
    }
    function playSuccess() { playTone(523, 0.09); setTimeout(() => playTone(659, 0.09), 70); setTimeout(() => playTone(784, 0.14), 140); }
    function playError() { playTone(240, 0.14, 'triangle'); }
    function toggleSound() {
      soundOn = !soundOn;
      document.getElementById('btn-sound').textContent = soundOn ? UI.sound_on : UI.sound_off;
    }

    const SPEECH_SUPPORTED = typeof window !== 'undefined' && Boolean(window.speechSynthesis) && typeof window.SpeechSynthesisUtterance !== 'undefined';
    const DEFAULT_AUDIO_LANG = ({ zh: 'zh-CN', ms: 'ms-MY', en: 'en-GB' })[DATA.meta.ui_lang || 'zh'] || 'zh-CN';
    if (!SPEECH_SUPPORTED) document.body.classList.add('no-speech');
    function speakWord(text, lang) {
      if (!SPEECH_SUPPORTED || !text) return;
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(String(text));
        u.lang = lang || DEFAULT_AUDIO_LANG;
        u.rate = 0.9;
        window.speechSynthesis.speak(u);
      } catch (e) {}
    }
    function speakQ(qid) {
      const q = findQ(qid);
      if (q && q.audio_text) speakWord(q.audio_text, q.audio_lang || DEFAULT_AUDIO_LANG);
    }
    function speakOpt(qid, idx) {
      const q = findQ(qid);
      if (!q) return;
      const opt = q.options && q.options[idx];
      const txt = (q.audio_options && q.audio_options[idx]) || (opt && typeof opt === 'object' && opt.audio_text) || '';
      const lang = (opt && typeof opt === 'object' && opt.audio_lang) || q.audio_lang || DEFAULT_AUDIO_LANG;
      if (txt) speakWord(txt, lang);
    }
    function speakSec(pageNum, secIdx) {
      const pObj = DATA.pages.find(p => p.page === pageNum);
      const sec = pObj && pObj.sections && pObj.sections[secIdx];
      if (sec && sec.audio_text) speakWord(sec.audio_text, sec.audio_lang || DEFAULT_AUDIO_LANG);
    }

    function escAttr(s) {
      return String(s == null ? '' : s)
        .replace(/&/g, '&amp;')
        .replace(/"/g, '&quot;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
    }
    function stripHtml(html) {
      const tmp = document.createElement('div');
      tmp.innerHTML = String(html == null ? '' : html);
      return (tmp.textContent || '').trim();
    }
    function htmlToPlainText(html) {
      const withBreaks = String(html == null ? '' : html)
        .replace(/<br\s*\/?>/gi, '\n')
        .replace(/<\/(p|div|li|tr)>/gi, '\n');
      const tmp = document.createElement('div');
      tmp.innerHTML = withBreaks;
      return (tmp.textContent || '').replace(/\n{3,}/g, '\n\n').trim();
    }
    function optLabel(o) {
      return (o && typeof o === 'object') ? String(o.label != null ? o.label : (o.value != null ? o.value : '')) : String(o == null ? '' : o);
    }
    function optVal(o) {
      return (o && typeof o === 'object') ? String(o.value != null ? o.value : (o.label != null ? o.label : '')) : String(o == null ? '' : o);
    }

    function normNum(s) { return String(s == null ? '' : s).replace(/[\s,，]/g, '').trim(); }
    function gcdInt(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a || 1; }

    const PINYIN_TONES = {
      a: ['a', 'ā', 'á', 'ǎ', 'à', 'a'],
      e: ['e', 'ē', 'é', 'ě', 'è', 'e'],
      i: ['i', 'ī', 'í', 'ǐ', 'ì', 'i'],
      o: ['o', 'ō', 'ó', 'ǒ', 'ò', 'o'],
      u: ['u', 'ū', 'ú', 'ǔ', 'ù', 'u'],
      'ü': ['ü', 'ǖ', 'ǘ', 'ǚ', 'ǜ', 'ü'],
    };
    function pinyinNumberToTone(str) {
      const base = String(str == null ? '' : str).normalize('NFC').toLowerCase().replace(/u:/g, 'ü').replace(/v/g, 'ü');
      return base.replace(/([a-zü]+)([1-5])/g, (full, syl, toneStr) => {
        const t = Number(toneStr);
        if (t === 5) return syl;
        let idx = -1;
        if (syl.includes('a')) idx = syl.indexOf('a');
        else if (syl.includes('o')) idx = syl.indexOf('o');
        else if (syl.includes('e')) idx = syl.indexOf('e');
        else if (syl.includes('iu')) idx = syl.indexOf('iu') + 1;
        else if (syl.includes('ui')) idx = syl.indexOf('ui') + 1;
        else {
          for (let k = 0; k < syl.length; k++) {
            if (PINYIN_TONES[syl[k]]) { idx = k; break; }
          }
        }
        if (idx < 0) return full;
        const ch = syl[idx];
        return syl.slice(0, idx) + PINYIN_TONES[ch][t] + syl.slice(idx + 1);
      });
    }

    function normText(s, opts) {
      const o = opts || {};
      let str = String(s == null ? '' : s).normalize('NFC');
      if (o.pinyin_mode) {
        str = pinyinNumberToTone(str);
      }
      if (o.keep_punct) {
        str = str.trim().replace(/\s+/g, ' ');
      } else {
        str = str
          .replace(/[\u2018\u2019\u02BC\u2032]/g, "'")
          .replace(/[\u201C\u201D]/g, '"')
          .replace(/[\s,，。、!！?？;；:：]/g, '')
          .replace(/\.+$/g, '');
      }
      if (!o.case_sensitive) {
        str = str.toLowerCase();
      }
      return str;
    }

    function gradeTextValue(userRaw, spec, parentQ) {
      const opts = {
        case_sensitive: spec.case_sensitive != null ? spec.case_sensitive : (parentQ && parentQ.case_sensitive != null ? parentQ.case_sensitive : false),
        keep_punct: spec.keep_punct != null ? spec.keep_punct : (parentQ && parentQ.keep_punct != null ? parentQ.keep_punct : false),
        pinyin_mode: spec.pinyin_mode != null ? spec.pinyin_mode : (parentQ && parentQ.pinyin_mode != null ? parentQ.pinyin_mode : false),
      };
      const rawTrim = String(userRaw == null ? '' : userRaw).trim();
      if (!rawTrim) return { empty: true, ok: false };
      const val = normText(userRaw, opts);
      if (!val) return { empty: true, ok: false };

      const ansList = Array.isArray(spec.answers)
        ? spec.answers
        : (spec.answer !== undefined && spec.answer !== null ? [spec.answer] : []);

      if (spec.numeric) {
        const uNumStr = normNum(userRaw).replace(/^rm\s*/i, '').replace(/%$/, '').trim();
        if (uNumStr !== '' && !isNaN(Number(uNumStr))) {
          const uNum = Number(uNumStr);
          if (ansList.some(a => {
            const tStr = normNum(a).replace(/^rm\s*/i, '').replace(/%$/, '').trim();
            return tStr !== '' && !isNaN(Number(tStr)) && Math.abs(uNum - Number(tStr)) < 1e-6;
          })) {
            return { empty: false, ok: true };
          }
        }
      }

      if (ansList.some(a => normText(a, opts) === val)) {
        return { empty: false, ok: true };
      }

      if (Array.isArray(spec.accept_keywords) && spec.accept_keywords.length > 0) {
        const kwOk = spec.accept_keywords.every(grp => {
          const list = Array.isArray(grp) ? grp : [grp];
          return list.some(kw => {
            const nk = normText(kw, opts);
            return nk.length > 0 && val.includes(nk);
          });
        });
        if (kwOk) return { empty: false, ok: true };
      }

      return { empty: false, ok: false };
    }

    function formatAnswerSummary(q) {
      if (q.display != null && String(q.display).trim() !== '') return stripHtml(q.display);
      if (q.type === 'choice' || q.type === 'number' || q.type === 'decimal') return stripHtml(q.answer);
      if (q.type === 'range_number') return stripHtml(q.exact);
      if (q.type === 'equation_unknown') return stripHtml(q.val_answer);
      if (q.type === 'text' && Array.isArray(q.answers) && q.answers.length) return stripHtml(q.answers[0]);
      return '';
    }

    function getAllQuestions() {
      const list = [];
      DATA.pages.forEach(p => p.sections.forEach(s => s.questions.forEach(q => list.push({ ...q, page: p.page, skill: s.skill }))));
      return list;
    }

    function updateHeaderStats() {
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      document.getElementById('stat-progress').textContent = UI.stat_tpl.replace('{done}', done).replace('{total}', all.length);
    }

    function renderModePills() {
      const wrap = document.getElementById('mode-pills');
      const mods = Array.isArray(DATA.meta.modules) ? DATA.meta.modules : [];
      const modBtns = mods.map(m => `
        <button type="button" class="btn btn-xs btn-soft ${currentView==='page' && activeModule===m.id ? 'active' : ''}"
          onclick="selectModule('${escAttr(m.id)}')">${m.label}</button>
      `).join('');
      wrap.innerHTML = `
        <button type="button" class="btn btn-xs btn-soft ${currentView==='lab' ? 'active' : ''}" onclick="openLab()">${UI.tab_lab}</button>
        ${modBtns}
        <button type="button" class="btn btn-xs btn-soft ${currentView==='report' ? 'active' : ''}" onclick="openReport()">${UI.tab_report}</button>
      `;
    }

    function renderPagePills() {
      const wrap = document.getElementById('page-pills');
      const visiblePages = activeModule === 'all' ? DATA.pages : DATA.pages.filter(p => p.module === activeModule);
      wrap.innerHTML = visiblePages.map(p => {
        const qs = p.sections.flatMap(s => s.questions);
        const okCnt = qs.filter(q => solvedMap[q.id]?.ok).length;
        const isDone = okCnt === qs.length && qs.length > 0;
        const isAct = currentView === 'page' && currentPageNum === p.page;
        const titleStr = String(p.title || '');
        const label = titleStr.startsWith('试卷二') ? titleStr.split('·')[0].trim() : UI.page_tpl.replace('{p}', p.page);
        return `<button type="button" class="pg-pill ${isAct ? 'active' : ''} ${isDone ? 'done' : ''}" onclick="openPage(${p.page})">
          ${isDone ? '✓ ' : ''}${label} <span style="opacity:.72;font-size:.72rem;">(${okCnt}/${qs.length})</span>
        </button>`;
      }).join('');
    }

    function selectModule(modId) {
      activeModule = modId;
      const first = DATA.pages.find(p => p.module === modId);
      if (first) openPage(first.page);
    }

    function openLab() {
      currentView = 'lab';
      document.getElementById('view-lab').style.display = 'block';
      document.getElementById('view-page').style.display = 'none';
      document.getElementById('view-report').style.display = 'none';
      renderModePills(); renderPagePills();
      history.replaceState(null, '', '#lab');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function openReport() {
      currentView = 'report';
      document.getElementById('view-lab').style.display = 'none';
      document.getElementById('view-page').style.display = 'none';
      document.getElementById('view-report').style.display = 'block';
      renderModePills(); renderPagePills();
      renderReport();
      history.replaceState(null, '', '#report');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function openPage(pageNum) {
      const pObj = DATA.pages.find(p => p.page === pageNum) || DATA.pages[0];
      currentView = 'page';
      currentPageNum = pObj.page;
      const hasModPills = Array.isArray(DATA.meta.modules) && DATA.meta.modules.length > 0;
      activeModule = hasModPills ? (pObj.module || 'all') : 'all';
      document.getElementById('view-lab').style.display = 'none';
      document.getElementById('view-report').style.display = 'none';
      document.getElementById('view-page').style.display = 'block';
      renderModePills(); renderPagePills();
      renderPageContent(pObj);
      history.replaceState(null, '', '#page=' + pObj.page);
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    const selectedChoices = {};
    const orderState = {};
    const classifyState = {};
    const matchingState = {};
    const wordBankState = {};
    const inlineChoiceState = {};
    const shadeGridState = {};
    const multiSelectState = {};
    const tfGroupState = {};

    function clearQuestionState(qid) {
      delete selectedChoices[qid];
      delete orderState[qid];
      delete classifyState[qid];
      delete matchingState[qid];
      delete wordBankState[qid];
      delete inlineChoiceState[qid];
      delete shadeGridState[qid];
      delete multiSelectState[qid];
      delete tfGroupState[qid];
    }

    function getMatchExpectedMap(q) {
      const exp = {};
      if (Array.isArray(q.answers)) {
        q.answers.forEach((ri, li) => { exp[li] = Number(ri); });
      } else if (q.answers && typeof q.answers === 'object') {
        for (let li = 0; li < q.left.length; li++) {
          exp[li] = Number(q.answers[String(li)]);
        }
      }
      return exp;
    }

    function wbGetExpected(q) {
      return Array.isArray(q.items) ? q.items.map(it => it.answer) : [...(q.answers || [])];
    }

    function getShadeTotal(q) {
      return (q.rows && q.cols) ? (Number(q.rows) * Number(q.cols)) : Number(q.total || 4);
    }

    function renderQuestionBody(q, solved) {
      const qid = q.id;
      clearQuestionState(qid);

      if (q.type === 'text' || q.type === 'number' || q.type === 'decimal' || q.type === 'range_number') {
        const pre = q.prefix ? `<span class="q-unit">${q.prefix}</span>` : '';
        const unit = q.unit ? `<span class="q-unit">${q.unit}</span>` : '';
        const ph = q.placeholder || (q.type === 'decimal' ? UI.ph_decimal : UI.ph_answer);
        return `<div class="input-row">
          ${pre}<input class="q-input" id="inp-${qid}" placeholder="${escAttr(ph)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">${unit}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'choice') {
        return `<div class="choice-row" id="ch-${qid}">
          ${q.options.map((opt, idx) => {
            const hasAudio = SPEECH_SUPPORTED && ((q.audio_options && q.audio_options[idx]) || (opt && typeof opt === 'object' && opt.audio_text));
            const audBtn = hasAudio ? `<button type="button" class="speak-btn speak-btn-sm" title="${escAttr(UI.btn_listen)}" onclick="event.stopPropagation();speakOpt('${qid}',${idx})">🔊</button>` : '';
            return `<span class="choice-wrap"><button type="button" class="choice-btn" data-idx="${idx}" onclick="pickChoice('${qid}',${idx},this)">${optLabel(opt)}</button>${audBtn}</span>`;
          }).join('')}
        </div>`;
      }
      if (q.type === 'divrem') {
        return `<div class="input-row">
          <input class="q-input q-input-sm" id="inp-${qid}-q" placeholder="${escAttr(UI.ph_quotient)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
          <span class="q-unit">${UI.ph_rem_sep}</span>
          <input class="q-input q-input-sm" id="inp-${qid}-r" placeholder="${escAttr(UI.ph_remainder)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'fraction') {
        const showWhole = q.mode !== 'improper';
        const unit = q.unit ? `<span class="q-unit">${q.unit}</span>` : '';
        return `<div class="input-row">
          <div class="frac-inp-wrap">
            ${showWhole ? `<input class="frac-whole" id="inp-${qid}-w" placeholder="${escAttr(UI.ph_whole)}" title="${escAttr(UI.ph_whole_title)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">` : ''}
            <div class="frac-stack">
              <input id="inp-${qid}-n" placeholder="${escAttr(UI.ph_num)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
              <div class="frac-bar"></div>
              <input id="inp-${qid}-d" placeholder="${escAttr(UI.ph_den)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
            </div>
          </div>
          ${unit}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'place_analysis') {
        return `<div class="slot-row">
          ${q.slots.map((sl, i) => `
            <input class="q-input q-input-sm" style="width:48px;min-width:46px;" id="inp-${qid}-${i}" placeholder="?" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
            <span>${sl}${i < q.slots.length - 1 ? ' +' : ''}</span>
          `).join('')}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'value_analysis') {
        return `<div class="slot-row">
          ${q.answers.map((_, i) => `
            <input class="q-input q-input-sm" style="width:86px;" id="inp-${qid}-${i}" placeholder="${escAttr(UI.ph_value)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
            ${i < q.answers.length - 1 ? '<span>+</span>' : ''}
          `).join('')}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'order') {
        orderState[qid] = [];
        return `
          <div class="order-bank" id="ob-${qid}">
            ${q.items.map((it, idx) => `<button type="button" class="order-chip" id="oc-${qid}-${idx}" onclick="orderPick('${qid}',${idx})">${it}</button>`).join('')}
          </div>
          <div class="order-slots" id="os-${qid}"><span style="color:var(--muted);font-size:0.82rem;">${UI.order_ph}</span></div>
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_order}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="orderReset('${qid}')">${UI.btn_reorder}</button>
          </div>
        `;
      }
      if (q.type === 'sequence') {
        let bIdx = 0;
        return `<div class="seq-row">
          ${q.nodes.map((nd, i) => {
            const sep = i < q.nodes.length - 1 ? '<span class="seq-arrow">→</span>' : '';
            if (!nd.blank && nd.fixed !== undefined) return `<span class="seq-fixed">${nd.fixed}</span>${sep}`;
            const html = `<input class="q-input q-input-sm" style="width:94px;" id="inp-${qid}-${bIdx}" placeholder="${escAttr(UI.ph_seq)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">${sep}`;
            bIdx++;
            return html;
          }).join('')}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
        </div>`;
      }
      if (q.type === 'custom_digits_order') {
        return `<div class="input-row">
          ${Array.from({length: q.count || 4}, (_, i) => `<input class="q-input q-input-sm" style="width:96px;" id="inp-${qid}-${i}" placeholder="${escAttr(UI.ph_nth.replace('{i}', i + 1))}">`).join('<span class="seq-arrow">&lt;</span>')}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_digits}</button>
        </div>`;
      }
      if (q.type === 'classify') {
        classifyState[qid] = { selectedGroupIdx: 0, placed: {} };
        const colClass = `cols-${Math.min(4, Math.max(2, q.groups.length))}`;
        return `
          <div class="q-subhint">${q.hint || UI.classify_hint}</div>
          <div class="classify-bank" id="cb-${qid}">
            ${q.items.map((it, idx) => `<button type="button" class="order-chip" id="cc-${qid}-${idx}" onclick="classifyPlace('${qid}',${idx})">${it}</button>`).join('')}
          </div>
          <div class="classify-cols ${colClass}">
            ${q.groups.map((g, gi) => {
              const gidKey = (g && g.id != null && String(g.id) !== '') ? String(g.id) : String(gi);
              return `
              <div class="classify-box ${gi===0?'active-target':''}" id="cbox-${qid}-${escAttr(gidKey)}" onclick="classifySelectGroup('${qid}',${gi})">
                <div class="classify-head"><span>${g.label}</span><span style="font-size:0.75rem;color:var(--accent-dark);">${UI.classify_select_box}</span></div>
                <div class="classify-items" id="citems-${qid}-${escAttr(gidKey)}"></div>
              </div>
            `; }).join('')}
          </div>
          <div class="input-row" style="margin-top:8px;">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_classify}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="classifyReset('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'rounding_table') {
        return `
          <div style="overflow-x:auto;">
            <table class="wb-table rt-table">
              <tr>${q.headers.map(h => `<th>${h}</th>`).join('')}</tr>
              ${q.rows.map((r, ri) => `
                <tr>
                  <td><b>${r.label}</b></td>
                  ${r.answers.map((_, ci) => `<td><input id="inp-${qid}-${ri}-${ci}" placeholder="..." onkeydown="if(event.key==='Enter')checkQ('${qid}')"></td>`).join('')}
                </tr>
              `).join('')}
            </table>
          </div>
          <div class="input-row"><button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_table}</button></div>
        `;
      }
      if (q.type === 'range_set') {
        return `<div class="input-row">
          ${Array.from({length: q.count}, (_, i) => `<input class="q-input q-input-sm" style="width:92px;" id="inp-${qid}-${i}" placeholder="${escAttr(UI.ph_range_set.replace('{i}', i + 1))}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">`).join('')}
          <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_range_set.replace('{n}', q.count)}</button>
        </div>`;
      }
      if (q.type === 'equation_unknown') {
        return `
          <div style="font-size:0.82rem;font-weight:800;color:var(--muted);">${UI.eq_step1}</div>
          <div class="choice-row" id="eqch-${qid}">
            ${q.eq_options.map((opt, idx) => `<button type="button" class="choice-btn" data-idx="${idx}" onclick="selectEqOpt('${qid}',${idx},this)">${opt}</button>`).join('')}
          </div>
          <div class="input-row" style="margin-top:4px;">
            <span style="font-size:0.84rem;font-weight:800;">${UI.eq_step2}</span>
            <input class="q-input q-input-sm" style="width:100px;" id="inp-${qid}-val" placeholder="${escAttr(UI.ph_value)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
            <span class="q-unit">${q.unit || ''}</span>
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
          </div>
        `;
      }
      if (q.type === 'multi_number') {
        return `<div class="multi-grid">
          ${q.fields.map((f, i) => `<label class="multi-item">${f.label}<input class="q-input" id="inp-${qid}-${i}" placeholder="${escAttr(UI.ph_number)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')"></label>`).join('')}
        </div>
        <div class="input-row"><button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_all}</button></div>`;
      }
      if (q.type === 'choice_and_proof') {
        return `
          <div class="multi-grid">
            ${q.fields.map((f, i) => `<label class="multi-item">${f.label}<input class="q-input" id="inp-${qid}-${i}" placeholder="${escAttr(UI.ph_proof)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')"></label>`).join('')}
          </div>
          ${q.choice_label ? `<div style="font-size:0.84rem;font-weight:800;margin-top:4px;">${q.choice_label}</div>` : ''}
          <div class="choice-row" id="cpch-${qid}">
            ${q.options.map((opt, idx) => `<button type="button" class="choice-btn" data-idx="${idx}" onclick="selectProofChoice('${qid}',${idx},this)">${opt}</button>`).join('')}
          </div>
          <div class="input-row"><button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_proof}</button></div>
        `;
      }

      /* === 9 NEW ENGINE v2 QUESTION TYPES === */
      if (q.type === 'matching') {
        matchingState[qid] = { activeLeft: null, pairs: {} };
        return `
          <div class="q-subhint">${q.hint || UI.match_hint}</div>
          <div class="match-grid" id="mg-${qid}">
            <div class="match-col">
              ${q.left.map((item, li) => `
                <button type="button" class="match-item" id="ml-${qid}-${li}" onclick="matchPickLeft('${qid}',${li})">
                  <span>${item}</span>
                  <span class="match-badge" id="mb-l-${qid}-${li}"></span>
                </button>
              `).join('')}
            </div>
            <div class="match-col">
              ${q.right.map((item, ri) => `
                <button type="button" class="match-item" id="mr-${qid}-${ri}" onclick="matchPickRight('${qid}',${ri})">
                  <span class="match-badge" id="mb-r-${qid}-${ri}"></span>
                  <span style="flex:1;">${item}</span>
                </button>
              `).join('')}
            </div>
          </div>
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="matchReset('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'word_bank') {
        const exp = wbGetExpected(q);
        wordBankState[qid] = { activeSlot: 0, slots: Array(exp.length).fill(null) };
        let bodyHtml = '';
        if (Array.isArray(q.items)) {
          bodyHtml = `<div class="wb-items">${q.items.map((it, si) => `
            <div class="wb-item-row">
              ${it.before || ''}<button type="button" class="wb-blank ${si === 0 ? 'active-blank' : ''}" id="wbs-${qid}-${si}" onclick="wbSelectSlot('${qid}',${si})">___</button>${it.after || ''}
            </div>
          `).join('')}</div>`;
        } else {
          let si = 0;
          const replaced = String(q.text_template || '').replace(/_{3,}/g, () => {
            const idx = si++;
            return `<button type="button" class="wb-blank ${idx === 0 ? 'active-blank' : ''}" id="wbs-${qid}-${idx}" onclick="wbSelectSlot('${qid}',${idx})">___</button>`;
          });
          bodyHtml = `<div class="wb-passage">${replaced}</div>`;
        }
        return `
          <div class="q-subhint">${q.hint || UI.wb_hint}</div>
          <div class="wb-bank" id="wbb-${qid}">
            ${q.bank.map((w, bi) => `<button type="button" class="wb-chip" id="wbc-${qid}-${bi}" onclick="wbPickChip('${qid}',${bi})">${w}</button>`).join('')}
          </div>
          ${bodyHtml}
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="wbReset('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'inline_choice') {
        inlineChoiceState[qid] = {};
        let bIdx = 0;
        const passage = q.segments.map(seg => {
          if (typeof seg === 'string') return seg;
          const ci = bIdx++;
          return `<span class="ic-group" id="icg-${qid}-${ci}">${seg.options.map((opt, oi) =>
            `<button type="button" class="ic-pill" id="icp-${qid}-${ci}-${oi}" onclick="pickInlineChoice('${qid}',${ci},${oi})">${opt}</button>`
          ).join('')}</span>`;
        }).join('');
        return `
          <div class="ic-passage">${passage}</div>
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="resetInlineChoice('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'multi_text') {
        return `
          <div class="multi-grid">
            ${q.fields.map((f, i) => `
              <label class="multi-item">
                <span>${f.label}</span>
                <div class="mt-input-wrap">
                  ${f.prefix ? `<span class="q-unit">${f.prefix}</span>` : ''}
                  <input class="q-input" id="inp-${qid}-${i}" placeholder="${escAttr(f.placeholder || UI.ph_answer)}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">
                  ${f.unit ? `<span class="q-unit">${f.unit}</span>` : ''}
                </div>
              </label>
            `).join('')}
          </div>
          <div class="input-row"><button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_all}</button></div>
        `;
      }
      if (q.type === 'data_table') {
        return `
          <div style="overflow-x:auto;">
            <table class="wb-table dt-table">
              <tr>${q.headers.map(h => `<th>${h}</th>`).join('')}</tr>
              ${q.rows.map((r, ri) => `
                <tr>
                  ${r.label !== undefined ? `<td class="dt-fixed">${r.label}</td>` : ''}
                  ${r.cells.map((c, ci) => {
                    if (c.fixed !== undefined && c.fixed !== null) {
                      return `<td class="dt-fixed">${c.fixed}</td>`;
                    }
                    return `<td><div class="dt-cell-wrap">${c.prefix ? `<span class="q-unit">${c.prefix}</span>` : ''}<input class="q-input" id="inp-${qid}-${ri}-${ci}" placeholder="${escAttr(c.placeholder || '...')}" onkeydown="if(event.key==='Enter')checkQ('${qid}')">${c.unit ? `<span class="q-unit">${c.unit}</span>` : ''}</div></td>`;
                  }).join('')}
                </tr>
              `).join('')}
            </table>
          </div>
          <div class="input-row"><button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_table}</button></div>
        `;
      }
      if (q.type === 'shade_grid') {
        shadeGridState[qid] = new Set();
        const total = getShadeTotal(q);
        const layout = q.layout || ((q.rows && q.cols) ? 'grid' : 'strip');
        const labels = Array.isArray(q.cell_labels) ? q.cell_labels : [];
        let stageHtml = '';
        if (layout === 'pie') {
          const cx = 110, cy = 110, r = 96;
          let shapes = '';
          if (total === 1) {
            shapes = `<circle class="sg-slice" id="sgc-${qid}-0" cx="${cx}" cy="${cy}" r="${r}" onclick="toggleShadeCell('${qid}',0)"/>`;
            if (labels[0]) shapes += `<text x="${cx}" y="${cy}" style="pointer-events:none;font-size:14px;font-weight:800;fill:#1e293b;" text-anchor="middle" dominant-baseline="central">${labels[0]}</text>`;
          } else {
            for (let i = 0; i < total; i++) {
              const a1 = (i / total) * 2 * Math.PI - Math.PI / 2;
              const a2 = ((i + 1) / total) * 2 * Math.PI - Math.PI / 2;
              const x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
              const x2 = cx + r * Math.cos(a2), y2 = cy + r * Math.sin(a2);
              const large = (a2 - a1) > Math.PI ? 1 : 0;
              shapes += `<path class="sg-slice" id="sgc-${qid}-${i}" d="M${cx},${cy} L${x1.toFixed(1)},${y1.toFixed(1)} A${r},${r} 0 ${large},1 ${x2.toFixed(1)},${y2.toFixed(1)} Z" onclick="toggleShadeCell('${qid}',${i})"/>`;
              if (labels[i]) {
                const am = (a1 + a2) / 2;
                const lx = cx + r * 0.62 * Math.cos(am);
                const ly = cy + r * 0.62 * Math.sin(am);
                shapes += `<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" style="pointer-events:none;font-size:13px;font-weight:800;fill:#1e293b;" text-anchor="middle" dominant-baseline="central">${labels[i]}</text>`;
              }
            }
          }
          stageHtml = `<svg class="sg-pie-svg" id="sg-${qid}" viewBox="0 0 220 220" width="210" height="210">${shapes}</svg>`;
        } else if (layout === 'strip') {
          stageHtml = `<div class="sg-strip" id="sg-${qid}">${Array.from({length: total}, (_, i) =>
            `<button type="button" class="sg-cell sg-strip-cell" id="sgc-${qid}-${i}" onclick="toggleShadeCell('${qid}',${i})">${labels[i] || ''}</button>`
          ).join('')}</div>`;
        } else {
          const cols = Number(q.cols || total);
          stageHtml = `<div class="sg-grid" id="sg-${qid}" style="--sg-cols:${cols};">${Array.from({length: total}, (_, i) =>
            `<button type="button" class="sg-cell" id="sgc-${qid}-${i}" onclick="toggleShadeCell('${qid}',${i})">${labels[i] || ''}</button>`
          ).join('')}</div>`;
        }
        return `
          <div class="sg-wrap">
            <div class="sg-counter" id="sgs-${qid}">${UI.shade_counter.replace('{n}', 0).replace('{total}', total)}</div>
            ${stageHtml}
            <div class="input-row">
              <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
              <button type="button" class="btn btn-soft btn-xs" onclick="resetShadeGrid('${qid}')">${UI.btn_reset}</button>
            </div>
          </div>
        `;
      }
      if (q.type === 'multi_select') {
        multiSelectState[qid] = new Set();
        return `
          <div class="choice-row" id="ms-${qid}">
            ${q.options.map((opt, idx) => {
              const hasAudio = SPEECH_SUPPORTED && ((q.audio_options && q.audio_options[idx]) || (opt && typeof opt === 'object' && opt.audio_text));
              const audBtn = hasAudio ? `<button type="button" class="speak-btn speak-btn-sm" title="${escAttr(UI.btn_listen)}" onclick="event.stopPropagation();speakOpt('${qid}',${idx})">🔊</button>` : '';
              return `<span class="choice-wrap"><button type="button" class="choice-btn ms-btn" id="msb-${qid}-${idx}" data-idx="${idx}" onclick="toggleMultiSelect('${qid}',${idx})"><span class="ms-check">☐</span><span>${optLabel(opt)}</span></button>${audBtn}</span>`;
            }).join('')}
          </div>
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="resetMultiSelect('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'true_false_group') {
        tfGroupState[qid] = {};
        const lbls = (Array.isArray(q.labels) && q.labels.length === 2) ? q.labels : ['✓', '✗'];
        return `
          <div class="tf-table" id="tf-${qid}">
            ${q.statements.map((st, ri) => `
              <div class="tf-row" id="tfr-${qid}-${ri}">
                <div class="tf-text">${st.text}</div>
                <div class="tf-btns">
                  <button type="button" class="tf-btn" id="tfb-${qid}-${ri}-t" onclick="pickTF('${qid}',${ri},true)">${lbls[0]}</button>
                  <button type="button" class="tf-btn" id="tfb-${qid}-${ri}-f" onclick="pickTF('${qid}',${ri},false)">${lbls[1]}</button>
                </div>
              </div>
            `).join('')}
          </div>
          <div class="input-row">
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_all}</button>
            <button type="button" class="btn btn-soft btn-xs" onclick="resetTFGroup('${qid}')">${UI.btn_reset}</button>
          </div>
        `;
      }
      if (q.type === 'guided_writing') {
        const minChars = (typeof q.min_chars === 'number' && q.min_chars > 0) ? q.min_chars : 6;
        const cuesHtml = (Array.isArray(q.cues) && q.cues.length)
          ? `<div class="gw-cues"><span class="q-subhint">${UI.gw_cues_label}</span>${q.cues.map((c, ci) =>
              `<button type="button" class="gw-cue-chip" onclick="gwInsertCue('${qid}',${ci})">${c}</button>`
            ).join('')}</div>`
          : '';
        const scafHtml = q.scaffold_prompt ? `<div class="gw-scaffold">${q.scaffold_prompt}</div>` : '';
        return `
          ${scafHtml}
          ${cuesHtml}
          <textarea class="q-textarea" id="inp-${qid}" rows="3" placeholder="${escAttr(q.placeholder || UI.ph_writing)}" oninput="gwUpdateCount('${qid}')"></textarea>
          <div class="input-row" style="justify-content:space-between;">
            <span class="gw-meta" id="gwc-${qid}">${UI.gw_chars.replace('{n}', 0).replace('{min}', minChars)}</span>
            <button type="button" class="btn btn-primary btn-xs" onclick="checkQ('${qid}')">${UI.btn_check_writing}</button>
          </div>
          <div class="gw-model ${solved ? 'revealed' : ''}" id="gw-model-${qid}">
            <strong>${UI.gw_model_label}</strong>
            <div class="gw-model-body">${q.model_answer || ''}</div>
          </div>
        `;
      }
      return '';
    }

    const WIDE_TYPES = new Set([
      'order', 'sequence', 'custom_digits_order', 'classify', 'rounding_table',
      'range_set', 'multi_number', 'choice_and_proof', 'place_analysis', 'equation_unknown',
      'matching', 'word_bank', 'inline_choice', 'multi_text', 'data_table',
      'true_false_group', 'guided_writing'
    ]);

    function renderPageContent(pObj) {
      const idx = DATA.pages.findIndex(p => p.page === pObj.page);
      const prev = idx > 0 ? DATA.pages[idx - 1] : null;
      const next = idx < DATA.pages.length - 1 ? DATA.pages[idx + 1] : null;

      const secHtml = pObj.sections.map((sec, sIdx) => {
        const stimRaw = sec.stimulus || sec.passage;
        const secAudBtn = (SPEECH_SUPPORTED && sec.audio_text)
          ? `<div style="margin-bottom:6px;"><button type="button" class="speak-btn" title="${escAttr(UI.btn_listen)}" onclick="speakSec(${pObj.page},${sIdx})">🔊 ${UI.btn_listen}</button></div>`
          : '';
        const stimHtml = stimRaw ? `<div class="stimulus-box">${secAudBtn}${stimRaw}</div>` : '';
        return `
        <section class="sec-block">
          <div class="sec-head">
            <div class="sec-title-wrap">
              <span class="sec-badge">${sec.code}</span>
              <h3>${sec.title}</h3>
            </div>
            <span class="skill-tag">${sec.skill}</span>
          </div>
          ${stimHtml}
          <div class="q-grid">
            ${sec.questions.map(q => {
              const isWide = Boolean(q.wide) || WIDE_TYPES.has(q.type)
                || (q.type === 'shade_grid' && ((q.cols || 0) > 6 || (q.total || 0) > 8))
                || (q.type === 'multi_select' && (q.options || []).length > 4)
                || (q.prompt && (q.prompt.includes('<svg') || q.prompt.includes('<table') || q.prompt.length > 90));
              const solved = Boolean(solvedMap[q.id]?.ok);
              const qAudBtn = (SPEECH_SUPPORTED && q.audio_text)
                ? `<button type="button" class="speak-btn" title="${escAttr(UI.btn_listen)}" onclick="event.stopPropagation();speakQ('${q.id}')">🔊</button>`
                : '';
              const ansSummary = solved ? formatAnswerSummary(q) : '';
              const solvedFb = solved
                ? (ansSummary ? UI.solved_with_ans.replace('{ans}', ansSummary) : UI.solved_plain)
                : '';
              const solHtml = q.solution
                ? `<div class="teacher-sol ${solved ? 'revealed' : ''}" id="sol-${q.id}"><strong>${UI.sol_label}</strong>${q.solution}</div>`
                : '';
              return `<article class="q-card ${isWide ? 'wide' : ''} ${solved ? 'state-ok' : ''}" id="card-${q.id}">
                <div class="q-top">
                  <span class="q-num">${q.num}</span>
                  ${q.badge ? `<span class="q-badge">${q.badge}</span>` : ''}
                  <div class="q-prompt">${q.prompt}</div>
                  ${qAudBtn}
                </div>
                ${renderQuestionBody(q, solved)}
                <div class="q-feedback ${solved ? 'ok' : ''}" id="fb-${q.id}">${solvedFb}</div>
                ${solHtml}
              </article>`;
            }).join('')}
          </div>
        </section>`;
      }).join('');

      document.getElementById('view-page').innerHTML = `
        <div class="page-header-bar">
          <h2>📖 ${pObj.title}</h2>
          <div style="display:flex;gap:7px;">
            <button type="button" class="btn btn-xs btn-soft" onclick="openLab()">${UI.btn_back_lab}</button>
            <button type="button" class="btn btn-xs btn-primary" onclick="openShareModal()">${UI.btn_share_page}</button>
          </div>
        </div>
        ${secHtml}
        <div class="page-footer-nav">
          ${prev ? `<button type="button" class="btn btn-soft" onclick="openPage(${prev.page})">${UI.btn_prev}（${String(prev.title || '').split('·')[0].trim()}）</button>` : `<button type="button" class="btn btn-soft" onclick="openLab()">${UI.btn_prev_lab}</button>`}
          ${next ? `<button type="button" class="btn btn-primary" onclick="openPage(${next.page})">${UI.btn_next}（${String(next.title || '').split('·')[0].trim()}） →</button>` : `<button type="button" class="btn btn-primary" onclick="openReport()">${UI.btn_next_report}</button>`}
        </div>
      `;
    }

    function pickChoice(qid, idx, btn) {
      const q = findQ(qid);
      if (!q) return;
      document.querySelectorAll(`#ch-${qid} .choice-btn`).forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedChoices[qid] = optVal(q.options[idx]);
      checkQ(qid);
    }
    function selectEqOpt(qid, idx, btn) {
      const q = findQ(qid);
      if (!q) return;
      document.querySelectorAll(`#eqch-${qid} .choice-btn`).forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedChoices[qid] = q.eq_options[idx];
      playTone(540, 0.05);
    }
    function selectProofChoice(qid, idx, btn) {
      const q = findQ(qid);
      if (!q) return;
      document.querySelectorAll(`#cpch-${qid} .choice-btn`).forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedChoices[qid] = q.options[idx];
      playTone(540, 0.05);
    }

    function orderPick(qid, idx) {
      const q = findQ(qid);
      if (!q) return;
      const chip = document.getElementById(`oc-${qid}-${idx}`);
      if (!chip || chip.classList.contains('used')) return;
      chip.classList.add('used');
      orderState[qid].push({ idx, label: q.items[idx] });
      playTone(540 + orderState[qid].length * 40, 0.05);
      renderOrderSlots(qid);
    }
    function orderRemove(qid, pos) {
      const item = orderState[qid].splice(pos, 1)[0];
      if (item && item.idx >= 0) {
        const chip = document.getElementById(`oc-${qid}-${item.idx}`);
        if (chip) chip.classList.remove('used');
      }
      renderOrderSlots(qid);
    }
    function orderReset(qid) {
      orderState[qid] = [];
      document.querySelectorAll(`#ob-${qid} .order-chip`).forEach(b => b.classList.remove('used'));
      renderOrderSlots(qid);
    }
    function renderOrderSlots(qid) {
      const el = document.getElementById(`os-${qid}`);
      if (!el) return;
      if (!orderState[qid] || !orderState[qid].length) {
        el.innerHTML = `<span style="color:var(--muted);font-size:0.82rem;">${UI.order_ph}</span>`;
        return;
      }
      el.innerHTML = orderState[qid].map((it, pos) =>
        `<button type="button" class="order-chip order-placed" onclick="orderRemove('${qid}',${pos})">${pos+1}. ${it.label} ×</button>`
      ).join('');
    }

    function classifyGroupKey(g, idx) {
      return (g && g.id != null && String(g.id) !== '') ? String(g.id) : String(idx);
    }
    function classifySelectGroup(qid, gi) {
      const q = findQ(qid);
      if (!q || !classifyState[qid]) return;
      classifyState[qid].selectedGroupIdx = gi;
      q.groups.forEach((g, i) => {
        const box = document.getElementById(`cbox-${qid}-${classifyGroupKey(g, i)}`);
        if (box) box.classList.toggle('active-target', i === gi);
      });
    }
    function classifyPlace(qid, idx) {
      const st = classifyState[qid];
      const chip = document.getElementById(`cc-${qid}-${idx}`);
      if (!st || !chip || chip.classList.contains('used')) return;
      st.placed[idx] = st.selectedGroupIdx;
      chip.classList.add('used');
      playTone(540 + (st.selectedGroupIdx % 4) * 55, 0.05);
      renderClassifyGroups(qid);
    }
    function classifyUnplace(qid, idx) {
      if (!classifyState[qid]) return;
      delete classifyState[qid].placed[idx];
      const chip = document.getElementById(`cc-${qid}-${idx}`);
      if (chip) chip.classList.remove('used');
      renderClassifyGroups(qid);
    }
    function classifyReset(qid) {
      if (!classifyState[qid]) return;
      classifyState[qid].placed = {};
      document.querySelectorAll(`#cb-${qid} .order-chip`).forEach(b => b.classList.remove('used'));
      renderClassifyGroups(qid);
    }
    function renderClassifyGroups(qid) {
      const q = findQ(qid);
      if (!q || !classifyState[qid]) return;
      q.groups.forEach((g, gi) => {
        const wrap = document.getElementById(`citems-${qid}-${classifyGroupKey(g, gi)}`);
        if (!wrap) return;
        const idxs = Object.entries(classifyState[qid].placed)
          .filter(([, v]) => v === gi)
          .map(([k]) => Number(k));
        wrap.innerHTML = idxs.map(idx =>
          `<button type="button" class="order-chip order-placed" onclick="event.stopPropagation();classifyUnplace('${qid}',${idx})">${q.items[idx]} ×</button>`
        ).join('');
      });
    }

    /* === Handlers for 9 New Engine v2 Question Types === */
    function matchPickLeft(qid, li) {
      const st = matchingState[qid];
      if (!st) return;
      st.activeLeft = (st.activeLeft === li) ? null : li;
      playTone(520, 0.05);
      renderMatching(qid);
    }
    function matchPickRight(qid, ri) {
      const st = matchingState[qid];
      if (!st) return;
      if (st.activeLeft !== null) {
        Object.keys(st.pairs).forEach(k => {
          if (st.pairs[k] === ri) delete st.pairs[k];
        });
        st.pairs[st.activeLeft] = ri;
        st.activeLeft = null;
        playTone(620, 0.05);
      } else {
        let removed = false;
        Object.keys(st.pairs).forEach(k => {
          if (st.pairs[k] === ri) { delete st.pairs[k]; removed = true; }
        });
        if (removed) playTone(440, 0.05);
      }
      renderMatching(qid);
    }
    function matchReset(qid) {
      if (!matchingState[qid]) return;
      matchingState[qid] = { activeLeft: null, pairs: {} };
      renderMatching(qid);
    }
    function renderMatching(qid) {
      const q = findQ(qid);
      const st = matchingState[qid];
      if (!q || !st) return;
      const rightToLeft = {};
      Object.entries(st.pairs).forEach(([li, ri]) => { rightToLeft[ri] = Number(li); });
      q.left.forEach((_, li) => {
        const btn = document.getElementById(`ml-${qid}-${li}`);
        const badge = document.getElementById(`mb-l-${qid}-${li}`);
        if (!btn || !badge) return;
        const isPaired = st.pairs[li] !== undefined;
        btn.classList.toggle('active-pick', st.activeLeft === li);
        btn.classList.toggle('paired', isPaired);
        btn.classList.remove('match-ok', 'match-err');
        badge.className = 'match-badge' + (isPaired ? ` mp-${li % 8}` : '');
        badge.textContent = isPaired ? String(li + 1) : '';
      });
      q.right.forEach((_, ri) => {
        const btn = document.getElementById(`mr-${qid}-${ri}`);
        const badge = document.getElementById(`mb-r-${qid}-${ri}`);
        if (!btn || !badge) return;
        const li = rightToLeft[ri];
        const isPaired = li !== undefined;
        btn.classList.toggle('paired', isPaired);
        btn.classList.remove('match-ok', 'match-err');
        badge.className = 'match-badge' + (isPaired ? ` mp-${li % 8}` : '');
        badge.textContent = isPaired ? String(li + 1) : '';
      });
    }

    function wbSelectSlot(qid, si) {
      const st = wordBankState[qid];
      if (!st) return;
      if (st.slots[si]) {
        st.slots[si] = null;
        playTone(440, 0.05);
      }
      st.activeSlot = si;
      renderWordBank(qid);
    }
    function wbPickChip(qid, bi) {
      const q = findQ(qid);
      const st = wordBankState[qid];
      if (!q || !st) return;
      const chip = document.getElementById(`wbc-${qid}-${bi}`);
      if (!q.allow_reuse && chip && chip.classList.contains('used')) return;
      let target = (st.activeSlot !== null && st.activeSlot >= 0 && st.activeSlot < st.slots.length)
        ? st.activeSlot
        : st.slots.findIndex(s => s === null);
      if (target < 0) return;
      st.slots[target] = { bankIdx: bi, text: q.bank[bi] };
      const nextEmpty = st.slots.findIndex((s, i) => i > target && s === null);
      const anyEmpty = nextEmpty >= 0 ? nextEmpty : st.slots.findIndex(s => s === null);
      st.activeSlot = anyEmpty >= 0 ? anyEmpty : null;
      playTone(580, 0.05);
      renderWordBank(qid);
    }
    function wbReset(qid) {
      const q = findQ(qid);
      if (!q || !wordBankState[qid]) return;
      wordBankState[qid] = { activeSlot: 0, slots: Array(wbGetExpected(q).length).fill(null) };
      renderWordBank(qid);
    }
    function renderWordBank(qid) {
      const q = findQ(qid);
      const st = wordBankState[qid];
      if (!q || !st) return;
      st.slots.forEach((slot, si) => {
        const btn = document.getElementById(`wbs-${qid}-${si}`);
        if (!btn) return;
        btn.innerHTML = slot ? slot.text : '___';
        btn.classList.toggle('filled', Boolean(slot));
        btn.classList.toggle('active-blank', st.activeSlot === si);
        btn.classList.remove('blank-ok', 'blank-err');
      });
      const usedSet = new Set(st.slots.filter(Boolean).map(s => s.bankIdx));
      q.bank.forEach((_, bi) => {
        const chip = document.getElementById(`wbc-${qid}-${bi}`);
        if (chip) chip.classList.toggle('used', !q.allow_reuse && usedSet.has(bi));
      });
    }

    function pickInlineChoice(qid, bIdx, oi) {
      if (!inlineChoiceState[qid]) inlineChoiceState[qid] = {};
      inlineChoiceState[qid][bIdx] = oi;
      const grp = document.getElementById(`icg-${qid}-${bIdx}`);
      if (grp) {
        grp.classList.remove('ic-ok', 'ic-err');
        grp.querySelectorAll('.ic-pill').forEach((p, i) => p.classList.toggle('selected', i === oi));
      }
      playTone(560, 0.05);
    }
    function resetInlineChoice(qid) {
      inlineChoiceState[qid] = {};
      const q = findQ(qid);
      if (!q) return;
      let bIdx = 0;
      q.segments.forEach(seg => {
        if (seg && typeof seg === 'object') {
          const grp = document.getElementById(`icg-${qid}-${bIdx}`);
          if (grp) {
            grp.classList.remove('ic-ok', 'ic-err');
            grp.querySelectorAll('.ic-pill').forEach(p => p.classList.remove('selected'));
          }
          bIdx++;
        }
      });
    }

    function updateShadeCounter(qid) {
      const q = findQ(qid);
      const el = document.getElementById(`sgs-${qid}`);
      if (!q || !el || !shadeGridState[qid]) return;
      el.textContent = UI.shade_counter.replace('{n}', shadeGridState[qid].size).replace('{total}', getShadeTotal(q));
    }
    function toggleShadeCell(qid, idx) {
      const set = shadeGridState[qid];
      if (!set) return;
      const cell = document.getElementById(`sgc-${qid}-${idx}`);
      if (set.has(idx)) {
        set.delete(idx);
        if (cell) cell.classList.remove('shaded');
        playTone(460, 0.05);
      } else {
        set.add(idx);
        if (cell) cell.classList.add('shaded');
        playTone(600, 0.05);
      }
      updateShadeCounter(qid);
    }
    function resetShadeGrid(qid) {
      const q = findQ(qid);
      if (!q || !shadeGridState[qid]) return;
      shadeGridState[qid].clear();
      const total = getShadeTotal(q);
      for (let i = 0; i < total; i++) {
        const cell = document.getElementById(`sgc-${qid}-${i}`);
        if (cell) cell.classList.remove('shaded');
      }
      updateShadeCounter(qid);
    }

    function toggleMultiSelect(qid, idx) {
      const set = multiSelectState[qid];
      if (!set) return;
      const btn = document.getElementById(`msb-${qid}-${idx}`);
      if (set.has(idx)) {
        set.delete(idx);
        if (btn) {
          btn.classList.remove('selected');
          const chk = btn.querySelector('.ms-check');
          if (chk) chk.textContent = '☐';
        }
        playTone(460, 0.05);
      } else {
        set.add(idx);
        if (btn) {
          btn.classList.add('selected');
          const chk = btn.querySelector('.ms-check');
          if (chk) chk.textContent = '☑';
        }
        playTone(580, 0.05);
      }
    }
    function resetMultiSelect(qid) {
      const q = findQ(qid);
      if (!q || !multiSelectState[qid]) return;
      multiSelectState[qid].clear();
      q.options.forEach((_, idx) => {
        const btn = document.getElementById(`msb-${qid}-${idx}`);
        if (btn) {
          btn.classList.remove('selected');
          const chk = btn.querySelector('.ms-check');
          if (chk) chk.textContent = '☐';
        }
      });
    }

    function pickTF(qid, ri, val) {
      if (!tfGroupState[qid]) tfGroupState[qid] = {};
      tfGroupState[qid][ri] = Boolean(val);
      const row = document.getElementById(`tfr-${qid}-${ri}`);
      if (row) row.classList.remove('tf-row-ok', 'tf-row-err');
      const bt = document.getElementById(`tfb-${qid}-${ri}-t`);
      const bf = document.getElementById(`tfb-${qid}-${ri}-f`);
      if (bt) bt.classList.toggle('selected', val === true);
      if (bf) bf.classList.toggle('selected', val === false);
      playTone(val ? 580 : 500, 0.05);
    }
    function resetTFGroup(qid) {
      const q = findQ(qid);
      if (!q) return;
      tfGroupState[qid] = {};
      q.statements.forEach((_, ri) => {
        const row = document.getElementById(`tfr-${qid}-${ri}`);
        if (row) row.classList.remove('tf-row-ok', 'tf-row-err');
        const bt = document.getElementById(`tfb-${qid}-${ri}-t`);
        const bf = document.getElementById(`tfb-${qid}-${ri}-f`);
        if (bt) bt.classList.remove('selected');
        if (bf) bf.classList.remove('selected');
      });
    }

    function gwUpdateCount(qid) {
      const q = findQ(qid);
      const ta = document.getElementById('inp-' + qid);
      const meta = document.getElementById('gwc-' + qid);
      if (!q || !ta || !meta) return;
      const minChars = (typeof q.min_chars === 'number' && q.min_chars > 0) ? q.min_chars : 6;
      meta.textContent = UI.gw_chars.replace('{n}', ta.value.trim().length).replace('{min}', minChars);
    }
    function gwInsertCue(qid, ci) {
      const q = findQ(qid);
      const ta = document.getElementById('inp-' + qid);
      if (!q || !ta || !Array.isArray(q.cues) || q.cues[ci] === undefined) return;
      const cue = stripHtml(q.cues[ci]);
      const cur = ta.value;
      const sep = cur.length > 0 && !/\s$/.test(cur) && /[A-Za-z0-9]$/.test(cur) && /^[A-Za-z0-9]/.test(cue) ? ' ' : '';
      ta.value = cur + sep + cue;
      ta.focus();
      gwUpdateCount(qid);
      playTone(540, 0.05);
    }

    function findQ(qid) {
      for (const p of DATA.pages) {
        for (const s of p.sections) {
          for (const q of s.questions) if (q.id === qid) return q;
        }
      }
      return null;
    }

    function setQResult(qid, ok, msg, warn = false) {
      const card = document.getElementById('card-' + qid);
      const fb = document.getElementById('fb-' + qid);
      if (card) card.classList.remove('state-ok', 'state-err');
      if (fb) fb.classList.remove('ok', 'err', 'warn');
      if (ok) {
        if (card) card.classList.add('state-ok');
        if (fb) { fb.classList.add('ok'); fb.textContent = '✅ ' + msg; }
        document.getElementById('sol-' + qid)?.classList.add('revealed');
        solvedMap[qid] = { ok: true, attempts: (solvedMap[qid]?.attempts || 0) + 1 };
        playSuccess();
        saveProgress();
      } else {
        if (card) card.classList.add('state-err');
        if (fb) { fb.classList.add(warn ? 'warn' : 'err'); fb.textContent = (warn ? '💡 ' : '❌ ') + msg; }
        solvedMap[qid] = { ok: solvedMap[qid]?.ok || false, attempts: (solvedMap[qid]?.attempts || 0) + 1 };
        playError();
        saveProgress();
      }
    }

    function checkQ(qid) {
      const q = findQ(qid);
      if (!q) return;

      if (q.type === 'text') {
        const res = gradeTextValue(document.getElementById('inp-' + qid).value, q, null);
        if (res.empty) return setQResult(qid, false, UI.err_empty_answer, true);
        const ansDisp = q.display != null ? q.display : (Array.isArray(q.answers) && q.answers.length ? q.answers[0] : '');
        return setQResult(qid, res.ok, res.ok
          ? (q.ok_msg || (String(ansDisp) !== '' ? UI.ok_text.replace('{ans}', stripHtml(ansDisp)) : UI.solved_ok))
          : (q.err_msg || q.hint || UI.err_text));
      }
      if (q.type === 'number') {
        const raw = normNum(document.getElementById('inp-' + qid).value).replace(/^rm\s*/i, '').trim();
        if (raw === '') return setQResult(qid, false, UI.err_empty_num, true);
        const target = normNum(q.answer).replace(/^rm\s*/i, '').trim();
        const ok = raw === target;
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_num.replace('{ans}', q.display || q.answer))
          : (q.err_msg || q.hint || UI.err_number));
      }
      if (q.type === 'decimal') {
        const raw = normNum(document.getElementById('inp-' + qid).value).replace(/^rm\s*/i, '').replace(/%$/, '').trim();
        const target = Number(normNum(q.answer).replace(/^rm\s*/i, '').replace(/%$/, '').trim());
        if (raw === '' || isNaN(Number(raw))) return setQResult(qid, false, UI.err_invalid_num, true);
        const ok = Math.abs(Number(raw) - target) < 1e-6;
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_num.replace('{ans}', q.display || q.answer))
          : (q.err_msg || q.hint || UI.err_decimal));
      }
      if (q.type === 'range_number') {
        const rawStr = normNum(document.getElementById('inp-' + qid).value).replace(/^rm\s*/i, '').replace(/%$/, '').trim();
        if (rawStr === '' || isNaN(Number(rawStr))) return setQResult(qid, false, UI.err_empty_range, true);
        const val = Number(rawStr);
        const ok = val >= q.min_val && val <= q.max_val;
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_range.replace('{ans}', q.display || q.exact))
          : (q.err_msg || q.hint || UI.err_range));
      }
      if (q.type === 'choice') {
        const val = selectedChoices[qid];
        const ok = val === q.answer;
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_choice.replace('{ans}', stripHtml(q.display || q.answer)))
          : (q.err_msg || q.hint || UI.err_choice));
      }
      if (q.type === 'divrem') {
        const qv = normNum(document.getElementById(`inp-${qid}-q`).value);
        const rv = normNum(document.getElementById(`inp-${qid}-r`).value || '0');
        const ok = qv === normNum(q.q) && rv === normNum(q.r);
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_divrem.replace('{ans}', q.display || `${q.q} ... ${q.r}`))
          : (q.err_msg || q.hint || UI.err_divrem));
      }
      if (q.type === 'fraction') {
        const wEl = document.getElementById(`inp-${qid}-w`);
        const w = wEl ? parseInt(normNum(wEl.value) || '0', 10) : 0;
        const n = parseInt(normNum(document.getElementById(`inp-${qid}-n`).value), 10);
        const d = parseInt(normNum(document.getElementById(`inp-${qid}-d`).value), 10);
        if (isNaN(n) || isNaN(d) || d <= 0) return setQResult(qid, false, UI.err_frac_empty, true);
        const userNum = w * d + n;
        const targetNum = (q.w || 0) * q.d + q.n;
        if (userNum * q.d !== targetNum * d) return setQResult(qid, false, q.err_msg || q.hint || UI.err_frac_val);
        if (q.mode === 'improper') {
          if (!(n === q.n && d === q.d)) return setQResult(qid, false, UI.err_frac_improper, true);
          return setQResult(qid, true, q.ok_msg || UI.ok_fraction.replace('{ans}', q.display || `${q.n}/${q.d}`));
        } else {
          if (n >= d) return setQResult(qid, false, UI.err_frac_mixed, true);
          if (gcdInt(n, d) > 1) return setQResult(qid, false, UI.err_frac_simp, true);
          return setQResult(qid, true, q.ok_msg || UI.ok_fraction.replace('{ans}', q.display || `${q.w ? q.w + ' ' : ''}${q.n}/${q.d}`));
        }
      }
      if (q.type === 'place_analysis') {
        const vals = q.slots.map((_, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value));
        const ok = vals.every((v, i) => v === normNum(q.answers[i]));
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_place.replace('{ans}', q.display || q.answers.join(' + ')))
          : (q.err_msg || q.hint || UI.err_place));
      }
      if (q.type === 'value_analysis') {
        const vals = q.answers.map((_, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value)).sort();
        const exp = q.answers.map(normNum).sort();
        const ok = vals.length === exp.length && vals.every((v, i) => v === exp[i]);
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_value.replace('{ans}', q.display || q.answers.join(' + ')))
          : (q.err_msg || q.hint || UI.err_value));
      }
      if (q.type === 'order') {
        const placed = (orderState[qid] || []).map(x => x.label);
        if (placed.length < q.answer.length) return setQResult(qid, false, UI.err_order_rem, true);
        const ok = placed.every((v, i) => v === q.answer[i]);
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_order)
          : (q.err_msg || q.hint || UI.err_order));
      }
      if (q.type === 'sequence') {
        const blanks = q.nodes.filter(n => n.blank);
        const ok = blanks.every((b, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value) === normNum(b.answer));
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_sequence)
          : (q.err_msg || q.hint || UI.err_sequence));
      }
      if (q.type === 'custom_digits_order') {
        const cnt = q.count || 4;
        const vals = Array.from({length: cnt}, (_, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value));
        if (vals.some(v => v.length !== q.digits.length || v[0] === '0')) return setQResult(qid, false, UI.err_digits_len, true);
        const sortedDigits = [...q.digits].map(String).sort().join('');
        if (vals.some(v => v.split('').sort().join('') !== sortedDigits)) return setQResult(qid, false, UI.err_digits_set.replace('{digits}', q.digits.join('、')), true);
        const nums = vals.map(Number);
        if (new Set(nums).size < cnt) return setQResult(qid, false, UI.err_digits_dup, true);
        let asc = true;
        for (let i = 0; i < nums.length - 1; i++) if (!(nums[i] < nums[i + 1])) asc = false;
        return setQResult(qid, asc, asc
          ? (q.ok_msg || UI.ok_digits)
          : (q.err_msg || q.hint || UI.err_digits_asc));
      }
      if (q.type === 'classify') {
        const placed = classifyState[qid]?.placed || {};
        const placedCount = Object.keys(placed).length;
        if (placedCount < q.items.length) {
          return setQResult(qid, false, UI.err_classify_rem.replace('{n}', q.items.length - placedCount), true);
        }
        const ok = q.groups.every((g, gi) => {
          const got = Object.entries(placed).filter(([, v]) => v === gi).map(([k]) => q.items[Number(k)]).sort();
          const exp = [...g.answers].sort();
          return got.length === exp.length && got.every((v, i) => v === exp[i]);
        });
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_classify)
          : (q.err_msg || q.hint || UI.err_classify));
      }
      if (q.type === 'rounding_table') {
        let allOk = true;
        let totalCells = 0;
        q.rows.forEach((r, ri) => r.answers.forEach((ans, ci) => {
          totalCells++;
          const inp = document.getElementById(`inp-${qid}-${ri}-${ci}`);
          const ok = normNum(inp.value) === normNum(ans);
          inp.classList.remove('cell-ok', 'cell-err');
          inp.classList.add(ok ? 'cell-ok' : 'cell-err');
          if (!ok) allOk = false;
        }));
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_rounding_table.replace('{n}', totalCells))
          : (q.err_msg || q.hint || UI.err_rounding_table));
      }
      if (q.type === 'range_set') {
        const rawStrs = Array.from({length: q.count}, (_, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value));
        if (rawStrs.some(r => r === '' || isNaN(Number(r)))) {
          return setQResult(qid, false, UI.err_range_set_empty.replace('{n}', q.count), true);
        }
        const vals = rawStrs.map(Number);
        if (new Set(vals).size < q.count) {
          return setQResult(qid, false, UI.err_range_set_dup.replace('{n}', q.count), true);
        }
        const ok = vals.every(v => v >= q.min_val && v <= q.max_val);
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_range_set.replace('{n}', q.count))
          : (q.err_msg || q.hint || UI.err_range_set));
      }
      if (q.type === 'equation_unknown') {
        const eqPicked = selectedChoices[qid];
        const vRaw = normNum(document.getElementById(`inp-${qid}-val`).value);
        if (!eqPicked) return setQResult(qid, false, UI.err_eq_pick, true);
        const ok = eqPicked === q.eq_answer && vRaw === normNum(q.val_answer);
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_eq.replace('{eq}', stripHtml(q.eq_answer)).replace('{val}', q.val_answer))
          : (q.err_msg || q.hint || (eqPicked !== q.eq_answer ? UI.err_eq_wrong : UI.err_eq_val)));
      }
      if (q.type === 'multi_number') {
        const ok = q.fields.every((f, i) => normNum(document.getElementById(`inp-${qid}-${i}`).value) === normNum(f.answer));
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_multi_number.replace('{n}', q.fields.length))
          : (q.err_msg || q.hint || UI.err_multi_number));
      }
      if (q.type === 'choice_and_proof') {
        const fieldsOk = q.fields.every((f, i) => {
          const r = normNum(document.getElementById(`inp-${qid}-${i}`).value);
          return r !== '' && !isNaN(Number(r)) && Math.abs(Number(r) - Number(normNum(f.answer))) < 1e-6;
        });
        const chOk = selectedChoices[qid] === q.choice_answer;
        const ok = fieldsOk && chOk;
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_proof.replace('{ans}', stripHtml(q.choice_answer)))
          : (q.err_msg || q.hint || (!fieldsOk ? UI.err_proof_fields : UI.err_proof_choice)));
      }

      /* === 9 NEW ENGINE v2 GRADERS === */
      if (q.type === 'matching') {
        const st = matchingState[qid] || { pairs: {} };
        if (Object.keys(st.pairs).length < q.left.length) {
          return setQResult(qid, false, UI.err_match_rem.replace('{n}', q.left.length), true);
        }
        const exp = getMatchExpectedMap(q);
        let allOk = true;
        q.left.forEach((_, li) => {
          const gotRi = st.pairs[li];
          const ok = gotRi === exp[li];
          if (!ok) allOk = false;
          const lBtn = document.getElementById(`ml-${qid}-${li}`);
          const rBtn = document.getElementById(`mr-${qid}-${gotRi}`);
          if (lBtn) { lBtn.classList.remove('match-ok', 'match-err'); lBtn.classList.add(ok ? 'match-ok' : 'match-err'); }
          if (rBtn) { rBtn.classList.remove('match-ok', 'match-err'); rBtn.classList.add(ok ? 'match-ok' : 'match-err'); }
        });
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_match)
          : (q.err_msg || q.hint || UI.err_match));
      }
      if (q.type === 'word_bank') {
        const st = wordBankState[qid];
        const exp = wbGetExpected(q);
        if (!st || st.slots.some(s => s === null)) {
          return setQResult(qid, false, UI.err_wb_rem, true);
        }
        const opts = { case_sensitive: Boolean(q.case_sensitive), keep_punct: Boolean(q.keep_punct), pinyin_mode: Boolean(q.pinyin_mode) };
        let allOk = true;
        exp.forEach((ans, si) => {
          const ok = normText(st.slots[si].text, opts) === normText(ans, opts);
          const btn = document.getElementById(`wbs-${qid}-${si}`);
          if (btn) { btn.classList.remove('blank-ok', 'blank-err'); btn.classList.add(ok ? 'blank-ok' : 'blank-err'); }
          if (!ok) allOk = false;
        });
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_wb)
          : (q.err_msg || q.hint || UI.err_wb));
      }
      if (q.type === 'inline_choice') {
        const st = inlineChoiceState[qid] || {};
        const blanks = q.segments.filter(seg => seg && typeof seg === 'object');
        for (let bIdx = 0; bIdx < blanks.length; bIdx++) {
          if (st[bIdx] === undefined) return setQResult(qid, false, UI.err_ic_rem, true);
        }
        let allOk = true;
        blanks.forEach((seg, bIdx) => {
          const picked = seg.options[st[bIdx]];
          const ok = picked === seg.answer;
          const grp = document.getElementById(`icg-${qid}-${bIdx}`);
          if (grp) { grp.classList.remove('ic-ok', 'ic-err'); grp.classList.add(ok ? 'ic-ok' : 'ic-err'); }
          if (!ok) allOk = false;
        });
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_ic)
          : (q.err_msg || q.hint || UI.err_ic));
      }
      if (q.type === 'multi_text') {
        let anyEmpty = false;
        let allOk = true;
        q.fields.forEach((f, i) => {
          const inp = document.getElementById(`inp-${qid}-${i}`);
          const res = gradeTextValue(inp.value, f, q);
          inp.classList.remove('cell-ok', 'cell-err');
          if (res.empty) {
            anyEmpty = true;
            inp.classList.add('cell-err');
            allOk = false;
          } else {
            inp.classList.add(res.ok ? 'cell-ok' : 'cell-err');
            if (!res.ok) allOk = false;
          }
        });
        if (anyEmpty) return setQResult(qid, false, UI.err_fill_all, true);
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_mt.replace('{n}', q.fields.length))
          : (q.err_msg || q.hint || UI.err_mt));
      }
      if (q.type === 'data_table') {
        let anyFilled = false;
        let allOk = true;
        let editableCount = 0;
        q.rows.forEach((r, ri) => r.cells.forEach((c, ci) => {
          if (c.fixed !== undefined && c.fixed !== null) return;
          editableCount++;
          const inp = document.getElementById(`inp-${qid}-${ri}-${ci}`);
          const res = gradeTextValue(inp.value, c, q);
          if (!res.empty) anyFilled = true;
          inp.classList.remove('cell-ok', 'cell-err');
          inp.classList.add(res.ok ? 'cell-ok' : 'cell-err');
          if (!res.ok) allOk = false;
        }));
        if (!anyFilled) return setQResult(qid, false, UI.err_empty_table, true);
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_dt.replace('{n}', editableCount))
          : (q.err_msg || q.hint || UI.err_dt));
      }
      if (q.type === 'shade_grid') {
        const set = shadeGridState[qid] || new Set();
        const targetCount = (Array.isArray(q.exact_cells) && q.exact_cells.length) ? q.exact_cells.length : Number(q.target || 0);
        if (set.size === 0 && targetCount > 0) return setQResult(qid, false, UI.err_shade_empty, true);
        let ok = false;
        if (Array.isArray(q.exact_cells) && q.exact_cells.length > 0) {
          ok = set.size === q.exact_cells.length && q.exact_cells.every(i => set.has(i));
        } else {
          ok = set.size === Number(q.target);
        }
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_shade)
          : (q.err_msg || q.hint || UI.err_shade));
      }
      if (q.type === 'multi_select') {
        const set = multiSelectState[qid] || new Set();
        if (set.size === 0) return setQResult(qid, false, UI.err_ms_empty, true);
        const got = new Set([...set].map(i => optVal(q.options[i])));
        const exp = new Set(q.answers);
        const ok = got.size === exp.size && [...exp].every(v => got.has(v));
        return setQResult(qid, ok, ok
          ? (q.ok_msg || UI.ok_ms)
          : (q.err_msg || q.hint || UI.err_ms));
      }
      if (q.type === 'true_false_group') {
        const st = tfGroupState[qid] || {};
        for (let ri = 0; ri < q.statements.length; ri++) {
          if (st[ri] === undefined) return setQResult(qid, false, UI.err_tf_rem, true);
        }
        let allOk = true;
        q.statements.forEach((item, ri) => {
          const ok = Boolean(st[ri]) === Boolean(item.answer);
          const row = document.getElementById(`tfr-${qid}-${ri}`);
          if (row) { row.classList.remove('tf-row-ok', 'tf-row-err'); row.classList.add(ok ? 'tf-row-ok' : 'tf-row-err'); }
          if (!ok) allOk = false;
        });
        return setQResult(qid, allOk, allOk
          ? (q.ok_msg || UI.ok_tf)
          : (q.err_msg || q.hint || UI.err_tf));
      }
      if (q.type === 'guided_writing') {
        const ta = document.getElementById('inp-' + qid);
        const trimmed = (ta ? ta.value : '').trim();
        const minChars = (typeof q.min_chars === 'number' && q.min_chars > 0) ? q.min_chars : 6;
        if (trimmed.length < minChars) {
          return setQResult(qid, false, q.err_msg || q.hint || UI.err_gw_short.replace('{n}', minChars), true);
        }
        if (Array.isArray(q.required_keywords) && q.required_keywords.length > 0) {
          const opts = { case_sensitive: Boolean(q.case_sensitive), keep_punct: Boolean(q.keep_punct), pinyin_mode: Boolean(q.pinyin_mode) };
          const normVal = normText(trimmed, opts);
          const missing = [];
          q.required_keywords.forEach(item => {
            const group = Array.isArray(item) ? item : [item];
            const found = group.some(kw => {
              const nk = normText(kw, opts);
              return nk.length > 0 && normVal.includes(nk);
            });
            if (!found) missing.push(group[0]);
          });
          if (missing.length > 0) {
            return setQResult(qid, false, q.err_msg || q.hint || UI.err_gw_kw.replace('{kw}', missing.join(' / ')), true);
          }
        }
        document.getElementById('gw-model-' + qid)?.classList.add('revealed');
        return setQResult(qid, true, q.ok_msg || UI.ok_gw);
      }
    }

    __TEACHER_ONLY_JS__

    function renderReport() {
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      const pct = all.length ? Math.round((done / all.length) * 100) : 0;
      const bySkill = {};
      all.forEach(q => {
        if (!bySkill[q.skill]) bySkill[q.skill] = { total: 0, ok: 0 };
        bySkill[q.skill].total++;
        if (solvedMap[q.id]?.ok) bySkill[q.skill].ok++;
      });
      const bars = Object.entries(bySkill).map(([sk, st]) => {
        const p = Math.round((st.ok / st.total) * 100);
        return `<div class="skill-bar-row">
          <span style="min-width:155px;">${sk}</span>
          <div class="skill-bar-track"><div class="skill-bar-fill" style="width:${p}%"></div></div>
          <span style="min-width:72px;text-align:right;">${st.ok}/${st.total} (${p}%)</span>
        </div>`;
      }).join('');
      document.getElementById('view-report').innerHTML = `
        <div class="sec-block">
          <div class="sec-head">
            <div class="sec-title-wrap"><span class="sec-badge">📊</span><h3>${DATA.meta.title_zh} · ${UI.report_title_suffix}</h3></div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <button type="button" class="btn btn-xs btn-primary" onclick="copyReportSummary(this)">${UI.report_copy}</button>
              <button type="button" class="btn btn-xs btn-soft" onclick="resetAllProgress()">${UI.report_reset}</button>
            </div>
          </div>
          <div class="report-grid">
            <div class="kpi-card"><div class="kpi-val">${done} / ${all.length}</div><div class="kpi-lbl">${UI.kpi_mastered}</div></div>
            <div class="kpi-card"><div class="kpi-val">${pct}%</div><div class="kpi-lbl">${UI.kpi_pct}</div></div>
            <div class="kpi-card"><div class="kpi-val">${DATA.pages.length} ${UI.kpi_page_unit}</div><div class="kpi-lbl">${UI.kpi_pages}</div></div>
          </div>
          <h4 style="margin-bottom:10px;font-weight:900;">${UI.report_by_skill}</h4>
          ${bars}
        </div>
      `;
    }

    function resetAllProgress() {
      if (confirm(UI.report_reset_confirm)) {
        solvedMap = {};
        saveProgress();
        renderReport();
      }
    }

    function copyReportSummary(btn) {
      const all = getAllQuestions();
      const done = all.filter(q => solvedMap[q.id]?.ok).length;
      const pct = all.length ? Math.round((done / all.length) * 100) : 0;
      const txt = UI.report_summary_tpl
        .replace('{grade}', DATA.meta.grade_zh || '')
        .replace('{subject}', DATA.meta.subject_zh || '')
        .replace('{title}', DATA.meta.title_zh || '')
        .replace('{done}', done)
        .replace('{total}', all.length)
        .replace('{pct}', pct);
      navigator.clipboard?.writeText(txt);
      btn.textContent = UI.report_copied;
      setTimeout(() => btn.textContent = UI.report_copy, 1800);
    }

    function closeShareModal() { document.getElementById('share-modal').classList.remove('open'); }
    function copyShareUrl(id, btn) {
      const el = document.getElementById(id);
      el.select();
      navigator.clipboard?.writeText(el.value);
      const old = btn.textContent;
      btn.textContent = UI.copied_link;
      setTimeout(() => btn.textContent = old, 1600);
    }

    let wbOn = false, wbColor = '#ef4444', wbDrawing = false;
    const wbCanvas = document.getElementById('wb-canvas');
    const wbCtx = wbCanvas.getContext('2d');
    function resizeWb() { wbCanvas.width = window.innerWidth; wbCanvas.height = window.innerHeight; }
    window.addEventListener('resize', resizeWb); resizeWb();
    function toggleWhiteboard() {
      wbOn = !wbOn;
      document.body.classList.toggle('wb-on', wbOn);
      document.getElementById('btn-wb').classList.toggle('active', wbOn);
    }
    function setWbColor(c, dot) {
      wbColor = c;
      document.querySelectorAll('.wb-dot').forEach(d => d.classList.remove('active'));
      dot.classList.add('active');
    }
    function clearWb() { wbCtx.clearRect(0, 0, wbCanvas.width, wbCanvas.height); }
    function wbPos(e) { const t = e.touches ? e.touches[0] : e; return { x: t.clientX, y: t.clientY }; }
    ['mousedown','touchstart'].forEach(ev => wbCanvas.addEventListener(ev, e => {
      if (!wbOn) return; wbDrawing = true; const p = wbPos(e);
      wbCtx.beginPath(); wbCtx.moveTo(p.x, p.y); e.preventDefault();
    }, { passive: false }));
    ['mousemove','touchmove'].forEach(ev => wbCanvas.addEventListener(ev, e => {
      if (!wbDrawing) return; const p = wbPos(e);
      wbCtx.strokeStyle = wbColor; wbCtx.lineWidth = 3.2; wbCtx.lineCap = 'round';
      wbCtx.lineTo(p.x, p.y); wbCtx.stroke(); e.preventDefault();
    }, { passive: false }));
    ['mouseup','touchend','mouseleave'].forEach(ev => wbCanvas.addEventListener(ev, () => wbDrawing = false));

    __LAB_JS__

    function bootFromHash() {
      const h = location.hash || '';
      const pm = h.match(/page=(\d+)/);
      if (pm) openPage(Number(pm[1]));
      else if (h.includes('report')) openReport();
      else openLab();
    }

    initConceptLab();
    updateHeaderStats();
    bootFromHash();
"""


TEACHER_ONLY_JS = r"""
    let teacherMode = true;
    function toggleTeacher(force) {
      teacherMode = typeof force === 'boolean' ? force : !teacherMode;
      document.body.classList.toggle('teacher-mode', teacherMode);
      const btn = document.getElementById('btn-teacher');
      if (btn) btn.textContent = teacherMode ? UI.btn_teacher_on : UI.btn_teacher_off;
      playTone(teacherMode ? 620 : 420, 0.07);
    }

    function fillCurrentPageAnswers() {
      const pObj = DATA.pages.find(p => p.page === currentPageNum);
      if (!pObj) return;
      pObj.sections.forEach(s => s.questions.forEach(q => {
        const qid = q.id;
        if (q.type === 'text') {
          const kwFallback = Array.isArray(q.accept_keywords)
            ? q.accept_keywords.map(g => Array.isArray(g) ? g[0] : g).join(' ')
            : '';
          const val = q.display != null ? q.display : (Array.isArray(q.answers) && q.answers.length ? q.answers[0] : kwFallback);
          document.getElementById('inp-' + qid).value = val != null ? val : '';
        }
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
          document.querySelectorAll(`#eqch-${qid} .choice-btn`).forEach((b, i) => b.classList.toggle('selected', q.eq_options[i] === q.eq_answer));
          document.getElementById(`inp-${qid}-val`).value = q.val_answer;
        }
        else if (q.type === 'choice_and_proof') {
          q.fields.forEach((f, i) => document.getElementById(`inp-${qid}-${i}`).value = f.answer);
          selectedChoices[qid] = q.choice_answer;
          document.querySelectorAll(`#cpch-${qid} .choice-btn`).forEach((b, i) => b.classList.toggle('selected', q.options[i] === q.choice_answer));
        }
        else if (q.type === 'choice') {
          selectedChoices[qid] = q.answer;
          document.querySelectorAll(`#ch-${qid} .choice-btn`).forEach((b, i) => b.classList.toggle('selected', optVal(q.options[i]) === q.answer));
        }
        else if (q.type === 'order') {
          const usedIdx = new Set();
          orderState[qid] = q.answer.map(lbl => {
            const idx = q.items.findIndex((it, i) => it === lbl && !usedIdx.has(i));
            if (idx >= 0) usedIdx.add(idx);
            return { idx, label: lbl };
          });
          document.querySelectorAll(`#ob-${qid} .order-chip`).forEach((b, i) => b.classList.toggle('used', usedIdx.has(i)));
          renderOrderSlots(qid);
        }
        else if (q.type === 'classify') {
          classifyState[qid].placed = {};
          const usedIdx = new Set();
          q.groups.forEach((g, gi) => g.answers.forEach(a => {
            const idx = q.items.findIndex((it, i) => it === a && !usedIdx.has(i));
            if (idx >= 0) { usedIdx.add(idx); classifyState[qid].placed[idx] = gi; }
          }));
          document.querySelectorAll(`#cb-${qid} .order-chip`).forEach((b, i) => b.classList.toggle('used', usedIdx.has(i)));
          renderClassifyGroups(qid);
        }
        else if (q.type === 'matching') {
          matchingState[qid] = { activeLeft: null, pairs: getMatchExpectedMap(q) };
          renderMatching(qid);
        }
        else if (q.type === 'word_bank') {
          const exp = wbGetExpected(q);
          const usedIdx = new Set();
          const opts = { case_sensitive: Boolean(q.case_sensitive), keep_punct: Boolean(q.keep_punct), pinyin_mode: Boolean(q.pinyin_mode) };
          const slots = exp.map(ans => {
            let bi = q.bank.findIndex((w, i) => w === ans && (q.allow_reuse || !usedIdx.has(i)));
            if (bi < 0) bi = q.bank.findIndex((w, i) => normText(w, opts) === normText(ans, opts) && (q.allow_reuse || !usedIdx.has(i)));
            if (bi >= 0) usedIdx.add(bi);
            return { bankIdx: bi, text: bi >= 0 ? q.bank[bi] : ans };
          });
          wordBankState[qid] = { activeSlot: null, slots };
          renderWordBank(qid);
        }
        else if (q.type === 'inline_choice') {
          inlineChoiceState[qid] = {};
          let bIdx = 0;
          q.segments.forEach(seg => {
            if (seg && typeof seg === 'object') {
              const oi = seg.options.indexOf(seg.answer);
              if (oi >= 0) {
                inlineChoiceState[qid][bIdx] = oi;
                const grp = document.getElementById(`icg-${qid}-${bIdx}`);
                if (grp) {
                  grp.classList.remove('ic-ok', 'ic-err');
                  grp.querySelectorAll('.ic-pill').forEach((p, i) => p.classList.toggle('selected', i === oi));
                }
              }
              bIdx++;
            }
          });
        }
        else if (q.type === 'multi_text') {
          q.fields.forEach((f, i) => {
            const kwFallback = Array.isArray(f.accept_keywords)
              ? f.accept_keywords.map(g => Array.isArray(g) ? g[0] : g).join(' ')
              : '';
            const val = f.display != null ? f.display : (Array.isArray(f.answers) && f.answers.length ? f.answers[0] : (f.answer != null ? f.answer : kwFallback));
            document.getElementById(`inp-${qid}-${i}`).value = val;
          });
        }
        else if (q.type === 'data_table') {
          q.rows.forEach((r, ri) => r.cells.forEach((c, ci) => {
            if (c.fixed !== undefined && c.fixed !== null) return;
            const kwFallback = Array.isArray(c.accept_keywords)
              ? c.accept_keywords.map(g => Array.isArray(g) ? g[0] : g).join(' ')
              : '';
            const val = c.display != null ? c.display : (Array.isArray(c.answers) && c.answers.length ? c.answers[0] : (c.answer != null ? c.answer : kwFallback));
            document.getElementById(`inp-${qid}-${ri}-${ci}`).value = val;
          }));
        }
        else if (q.type === 'shade_grid') {
          const total = getShadeTotal(q);
          const cells = (Array.isArray(q.exact_cells) && q.exact_cells.length > 0)
            ? q.exact_cells
            : Array.from({length: Number(q.target || 0)}, (_, i) => i);
          shadeGridState[qid] = new Set(cells);
          for (let i = 0; i < total; i++) {
            const el = document.getElementById(`sgc-${qid}-${i}`);
            if (el) el.classList.toggle('shaded', shadeGridState[qid].has(i));
          }
          updateShadeCounter(qid);
        }
        else if (q.type === 'multi_select') {
          const expSet = new Set(q.answers);
          multiSelectState[qid] = new Set();
          q.options.forEach((opt, idx) => {
            const isAns = expSet.has(optVal(opt));
            if (isAns) multiSelectState[qid].add(idx);
            const btn = document.getElementById(`msb-${qid}-${idx}`);
            if (btn) {
              btn.classList.toggle('selected', isAns);
              const chk = btn.querySelector('.ms-check');
              if (chk) chk.textContent = isAns ? '☑' : '☐';
            }
          });
        }
        else if (q.type === 'true_false_group') {
          tfGroupState[qid] = {};
          q.statements.forEach((st, ri) => {
            const v = Boolean(st.answer);
            tfGroupState[qid][ri] = v;
            const row = document.getElementById(`tfr-${qid}-${ri}`);
            if (row) row.classList.remove('tf-row-ok', 'tf-row-err');
            const bt = document.getElementById(`tfb-${qid}-${ri}-t`);
            const bf = document.getElementById(`tfb-${qid}-${ri}-f`);
            if (bt) bt.classList.toggle('selected', v === true);
            if (bf) bf.classList.toggle('selected', v === false);
          });
        }
        else if (q.type === 'guided_writing') {
          const ta = document.getElementById('inp-' + qid);
          if (ta) ta.value = htmlToPlainText(q.model_answer || '');
          gwUpdateCount(qid);
          document.getElementById('gw-model-' + qid)?.classList.add('revealed');
        }
        const fbEl = document.getElementById('fb-' + qid);
        if (fbEl) fbEl.textContent = UI.teacher_filled_fb;
      }));
      playTone(660, 0.08);
    }

    function resetCurrentPage() {
      const pObj = DATA.pages.find(p => p.page === currentPageNum);
      if (!pObj) return;
      pObj.sections.forEach(s => s.questions.forEach(q => {
        delete solvedMap[q.id];
        clearQuestionState(q.id);
      }));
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
"""

STUDENT_ONLY_JS = r"""
    function openShareModal() {
      const hash = currentView === 'lab' ? '#lab' : (currentView === 'report' ? '#report' : `#page=${currentPageNum}`);
      document.getElementById('share-student-url').value = location.href.split('#')[0] + hash;
      document.getElementById('share-modal').classList.add('open');
    }
"""


def build_workbook_html(meta, pages, output_path, edition="student", student_rel_from_teacher=None):
    is_teacher = (edition == "teacher")
    lab_html, lab_js = LAB_REGISTRY.get(meta.get("lab_type", "whole_numbers"), (LAB_HTML_WHOLE_NUMBERS, LAB_JS_WHOLE_NUMBERS))

    ui_lang = (meta.get("ui_lang") or "zh").strip().lower()
    if ui_lang not in HTML_LANG_MAP:
        ui_lang = "zh"
    html_lang = HTML_LANG_MAP[ui_lang]
    sol_label = _resolve_sol_label(meta, ui_lang)
    ui, client_ui = _get_ui_strings(ui_lang, is_teacher, sol_label)

    # Clean meta for student edition (strictly strip all teacher/drive fields)
    clean_meta = dict(meta)
    clean_meta["edition"] = edition
    clean_meta["ui_lang"] = ui_lang
    if not is_teacher:
        for _k in ("drive_source_url", "driveUrl", "teacherHref", "student_rel_path"):
            clean_meta.pop(_k, None)
        clean_meta["hub_path"] = "../../student.html"
    else:
        clean_meta["hub_path"] = "../../../index.html"
        clean_meta["student_rel_path"] = student_rel_from_teacher or ""

    payload = json.dumps({"meta": clean_meta, "pages": pages}, ensure_ascii=False).replace("</", "<\\/")
    client_ui_json = json.dumps(client_ui, ensure_ascii=False).replace("</", "<\\/")

    back_link_html = (
        f'<a class="hub-back" href="../../../index.html">{ui["back_link"]}</a>'
        if is_teacher
        else f'<a class="hub-back" href="../../student.html">{ui["back_link"]}</a>'
    )
    edition_pill_html = (
        f'<span class="edition-pill ed-teacher">{ui["edition_pill"]}</span>'
        if is_teacher
        else f'<span class="edition-pill ed-student">{ui["edition_pill"]}</span>'
    )
    teacher_btn_html = (
        f'<button type="button" class="btn btn-teacher" id="btn-teacher" onclick="toggleTeacher()">{ui["btn_teacher_on"]}</button>'
        if is_teacher
        else ""
    )

    drive_btn_html = (
        f'<a class="btn btn-xs btn-soft" href="{meta["drive_source_url"]}" target="_blank" rel="noopener">{ui["btn_open_pptx"]}</a>'
        if (is_teacher and meta.get("drive_source_url"))
        else ""
    )

    teacher_bar_html = f"""
    <div class="teacher-bar">
      <div class="teacher-bar-txt">{ui["teacher_bar_txt"]}</div>
      <div style="display:flex;gap:7px;flex-wrap:wrap;">
        <button type="button" class="btn btn-xs btn-primary" onclick="fillCurrentPageAnswers()">{ui["btn_fill_answers"]}</button>
        <button type="button" class="btn btn-xs btn-soft" onclick="resetCurrentPage()">{ui["btn_reset_page"]}</button>
        {drive_btn_html}
      </div>
    </div>
    """ if is_teacher else ""

    share_modal_html = f"""
    <div class="modal-backdrop" id="share-modal" onclick="if(event.target===this)closeShareModal()">
      <div class="modal-card">
        <h3>{ui["share_teacher_title"]}</h3>
        <p style="font-size:0.86rem;color:var(--muted);margin-bottom:10px;">
          {ui["share_teacher_desc"]}
        </p>
        <div style="font-size:0.8rem;font-weight:800;color:#065f46;">{ui["share_student_lbl"]}</div>
        <input class="share-url-box" id="share-student-url" readonly />
        <div style="font-size:0.8rem;font-weight:800;color:var(--teacher);">{ui["share_teacher_lbl"]}</div>
        <input class="share-url-box" id="share-teacher-url" readonly />
        <div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;">
          <button type="button" class="btn btn-soft" onclick="copyShareUrl('share-teacher-url', this)">{ui["btn_copy_teacher"]}</button>
          <button type="button" class="btn btn-primary" onclick="copyShareUrl('share-student-url', this)">{ui["btn_copy_student"]}</button>
          <button type="button" class="btn btn-soft" onclick="closeShareModal()">{ui["btn_close"]}</button>
        </div>
      </div>
    </div>
    """ if is_teacher else f"""
    <div class="modal-backdrop" id="share-modal" onclick="if(event.target===this)closeShareModal()">
      <div class="modal-card">
        <h3>{ui["share_student_title"]}</h3>
        <p style="font-size:0.86rem;color:var(--muted);margin-bottom:10px;">
          {ui["share_student_desc"]}
        </p>
        <input class="share-url-box" id="share-student-url" readonly />
        <div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;">
          <button type="button" class="btn btn-primary" onclick="copyShareUrl('share-student-url', this)">{ui["btn_copy_link"]}</button>
          <button type="button" class="btn btn-soft" onclick="closeShareModal()">{ui["btn_close"]}</button>
        </div>
      </div>
    </div>
    """

    teacher_only_js = TEACHER_ONLY_JS if is_teacher else STUDENT_ONLY_JS
    body_class = ' class="teacher-mode"' if is_teacher else ""
    storage_suffix = "_teacher_v1" if is_teacher else "_student_v1"

    css_tokens = {
        "__ACCENT__": meta["accent"],
        "__ACCENT_DARK__": meta["accent_dark"],
        "__ACCENT_SOFT__": meta["accent_soft"],
    }
    rendered_css = re.sub(
        "|".join(re.escape(k) for k in css_tokens),
        lambda m: css_tokens[m.group(0)],
        ENGINE_CSS,
    )

    js_tokens = {
        "__PAYLOAD__": payload,
        "__UI_JSON__": client_ui_json,
        "__STORAGE_SUFFIX__": storage_suffix,
        "__TEACHER_ONLY_JS__": teacher_only_js,
        "__LAB_JS__": lab_js,
    }
    rendered_js = re.sub(
        "|".join(re.escape(k) for k in js_tokens),
        lambda m: js_tokens[m.group(0)],
        ENGINE_JS_TEMPLATE,
    )

    html = f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{meta['grade_zh']}{meta['subject_zh']} · {meta['title_zh']}（{ui['edition_tag']}）</title>
  <meta name="description" content="{meta['subtitle']}（{ui['edition_tag']}）" />
  <style>{rendered_css}  </style>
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
          <span class="stat-chip" id="stat-progress">{ui['stat_init']}</span>
          {teacher_btn_html}
          <button type="button" class="btn btn-soft btn-wb" id="btn-wb" onclick="toggleWhiteboard()">{ui['wb_btn']}</button>
          <button type="button" class="btn btn-soft" id="btn-sound" onclick="toggleSound()">{ui['sound_on']}</button>
          <button type="button" class="btn btn-primary" onclick="openShareModal()">{ui['btn_share']}</button>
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
    <span style="font-size:0.8rem;font-weight:800;">{ui['wb_btn']}</span>
    <div class="wb-dot active" style="background:#ef4444" onclick="setWbColor('#ef4444',this)"></div>
    <div class="wb-dot" style="background:#2563eb" onclick="setWbColor('#2563eb',this)"></div>
    <div class="wb-dot" style="background:#10b981" onclick="setWbColor('#10b981',this)"></div>
    <div class="wb-dot" style="background:#0f172a" onclick="setWbColor('#0f172a',this)"></div>
    <button type="button" class="btn btn-xs btn-soft" onclick="clearWb()">{ui['wb_clear']}</button>
    <button type="button" class="btn btn-xs btn-primary" onclick="toggleWhiteboard()">{ui['wb_done']}</button>
  </div>

  <script>{rendered_js}  </script>
</body>
</html>
"""
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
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
