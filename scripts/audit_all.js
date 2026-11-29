// Strict automated audit: JS syntax, 27-type question schema & answer-key integrity,
// unique question IDs, catalog integrity, and Student Edition isolation security.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');

const FORBIDDEN_IN_STUDENT = [
  'id="btn-teacher"',
  'toggleTeacher',
  'fillCurrentPageAnswers',
  '一键填入本页答案',
  '教师模式',
  'teacherHref',
  'lessons/teacher/',
  'drive_source_url',
  'driveUrl',
  'drive.google.com',
  '#teacher=1',
];

const FORBIDDEN_IN_STUDENT_CATALOG = [
  'teacherHref',
  'driveUrl',
  'drive_source_url',
  'drive.google.com',
  'lessons/teacher/',
  'id="btn-teacher"',
  'toggleTeacher',
  'fillCurrentPageAnswers',
  '一键填入本页答案',
  '教师模式',
  '#teacher=1',
];

const VALID_QUESTION_TYPES = new Set([
  // 18 existing types
  'number', 'decimal', 'text', 'choice', 'divrem', 'fraction',
  'place_analysis', 'value_analysis', 'order', 'sequence',
  'custom_digits_order', 'classify', 'rounding_table', 'range_number',
  'range_set', 'equation_unknown', 'multi_number', 'choice_and_proof',
  // 9 new Engine v2 types
  'matching', 'word_bank', 'inline_choice', 'multi_text', 'data_table',
  'shade_grid', 'multi_select', 'true_false_group', 'guided_writing',
]);

const isNonEmptyStr = v => typeof v === 'string' && v.trim().length > 0;
const isFiniteNum = v => typeof v === 'number' && Number.isFinite(v);
// Allows "0" and 0; rejects "", "   ", null, undefined, NaN, objects/arrays
const isScalarAnswer = v => isNonEmptyStr(v) || isFiniteNum(v);
const normNumStr = v => String(v).replace(/[\s,，]/g, '');
const isValidKeywordGroups = v =>
  Array.isArray(v) && v.length > 0 &&
  v.every(grp => Array.isArray(grp) && grp.length > 0 && grp.every(isNonEmptyStr));

function getOptVal(o) {
  if (typeof o === 'string') return o;
  if (o && typeof o === 'object') {
    if (o.value !== undefined) return String(o.value);
    if (o.label !== undefined) return String(o.label);
  }
  return null;
}

function isValidOptionItem(o) {
  if (typeof o === 'string') return isNonEmptyStr(o);
  if (o && typeof o === 'object') {
    return isNonEmptyStr(o.label !== undefined ? o.label : o.value);
  }
  return false;
}

function validateQuestionErrors(q, rel) {
  const ctx = `${rel} [${q && q.id ? q.id : 'missing-id'}]`;
  const errors = [];
  const fail = msg => {
    errors.push(`Schema error in ${ctx}: ${msg}`);
  };

  if (!q || typeof q !== 'object') {
    fail('question must be an object');
    return errors;
  }
  if (!isNonEmptyStr(q.id)) fail('missing or empty q.id');
  if (!isNonEmptyStr(q.type) || !VALID_QUESTION_TYPES.has(q.type)) {
    fail(`unknown or missing q.type "${q.type}"`);
    return errors;
  }
  if (!isScalarAnswer(q.num)) fail('missing or empty q.num');
  if (!isNonEmptyStr(q.prompt)) fail('missing or empty q.prompt');
  if (q.type === 'guided_writing') {
    if (!isNonEmptyStr(q.solution) && !isNonEmptyStr(q.model_answer)) {
      fail('guided_writing requires non-empty model_answer or solution');
    }
  } else if (!isNonEmptyStr(q.solution)) {
    fail('missing or empty q.solution');
  }

  switch (q.type) {
    case 'number': {
      if (!isScalarAnswer(q.answer)) fail('number requires scalar q.answer');
      break;
    }
    case 'decimal': {
      if (!isScalarAnswer(q.answer)) {
        fail('decimal requires scalar q.answer');
      } else {
        const cleaned = String(q.answer).trim().replace(/^RM\s*/i, '').replace(/%$/, '').replace(/[\s,，]/g, '');
        if (!cleaned || Number.isNaN(Number(cleaned))) {
          fail(`decimal q.answer "${q.answer}" is not numeric`);
        }
      }
      break;
    }
    case 'text': {
      const hasAnswers = Array.isArray(q.answers) && q.answers.length > 0 && q.answers.every(isScalarAnswer);
      const hasKw = isValidKeywordGroups(q.accept_keywords);
      if (q.accept_keywords !== undefined && !hasKw) {
        fail('text q.accept_keywords must be non-empty array of non-empty string arrays');
      }
      if (!hasAnswers && !hasKw) {
        fail('text requires non-empty q.answers or valid q.accept_keywords');
      }
      break;
    }
    case 'choice': {
      if (!Array.isArray(q.options) || q.options.length < 2 || !q.options.every(isValidOptionItem)) {
        fail('choice requires q.options array with >= 2 valid items');
      } else {
        const vals = q.options.map(getOptVal);
        if (!isNonEmptyStr(q.answer) || !vals.includes(q.answer)) {
          fail(`choice q.answer "${q.answer}" must be non-empty and match an option`);
        }
      }
      break;
    }
    case 'divrem': {
      if (!isScalarAnswer(q.q) || !isScalarAnswer(q.r)) {
        fail('divrem requires scalar q.q and q.r');
      }
      break;
    }
    case 'fraction': {
      if (!isFiniteNum(q.n) || q.n < 0) fail('fraction requires finite q.n >= 0');
      if (!isFiniteNum(q.d) || q.d <= 0) fail('fraction requires finite q.d > 0');
      if (q.w !== undefined && (!isFiniteNum(q.w) || q.w < 0)) fail('fraction q.w must be finite >= 0');
      if (!((q.w || 0) > 0 || q.n > 0)) fail('fraction requires (w > 0 || n > 0)');
      break;
    }
    case 'place_analysis': {
      if (!Array.isArray(q.slots) || q.slots.length < 1 || !q.slots.every(isNonEmptyStr)) {
        fail('place_analysis requires non-empty q.slots strings');
      } else if (!Array.isArray(q.answers) || q.answers.length !== q.slots.length || !q.answers.every(isScalarAnswer)) {
        fail('place_analysis requires q.answers matching q.slots length');
      }
      break;
    }
    case 'value_analysis': {
      if (!Array.isArray(q.answers) || q.answers.length < 1 || !q.answers.every(isScalarAnswer)) {
        fail('value_analysis requires non-empty q.answers');
      }
      break;
    }
    case 'order': {
      if (!Array.isArray(q.items) || q.items.length < 2 || !q.items.every(isNonEmptyStr)) {
        fail('order requires q.items with >= 2 non-empty strings');
      } else if (!Array.isArray(q.answer) || q.answer.length !== q.items.length || !q.answer.every(isNonEmptyStr)) {
        fail('order requires q.answer matching q.items length');
      } else {
        const s1 = [...q.items].sort();
        const s2 = [...q.answer].sort();
        if (!s1.every((v, i) => v === s2[i])) {
          fail('order q.answer must be a permutation of q.items');
        }
      }
      break;
    }
    case 'sequence': {
      if (!Array.isArray(q.nodes) || q.nodes.length < 2) {
        fail('sequence requires >= 2 nodes');
        break;
      }
      let blanks = 0;
      for (const nd of q.nodes) {
        if (!nd || typeof nd !== 'object') {
          fail('sequence node must be an object');
          continue;
        }
        if (nd.blank === true) {
          if (!isScalarAnswer(nd.answer)) fail('sequence blank node requires scalar answer');
          blanks++;
        } else if (!isScalarAnswer(nd.fixed)) {
          fail('sequence fixed node requires scalar fixed value');
        }
      }
      if (blanks < 1) fail('sequence requires at least 1 blank node');
      break;
    }
    case 'custom_digits_order': {
      if (!Array.isArray(q.digits) || q.digits.length < 2 || !q.digits.every(isScalarAnswer)) {
        fail('custom_digits_order requires q.digits with >= 2 items');
      }
      if (!isFiniteNum(q.count) || q.count < 1) fail('custom_digits_order requires q.count >= 1');
      if (!Array.isArray(q.sample) || q.sample.length !== q.count || !q.sample.every(isScalarAnswer)) {
        fail('custom_digits_order requires q.sample matching q.count');
      }
      break;
    }
    case 'classify': {
      if (!Array.isArray(q.items) || q.items.length < 2 || !q.items.every(isNonEmptyStr)) {
        fail('classify requires q.items with >= 2 non-empty strings');
      } else if (!Array.isArray(q.groups) || q.groups.length < 2 || q.groups.length > 4) {
        fail('classify requires 2..4 groups');
      } else {
        const itemCounts = new Map();
        for (const it of q.items) itemCounts.set(it, (itemCounts.get(it) || 0) + 1);
        const assignedCounts = new Map();
        let totalAssigned = 0;
        let groupSchemaOk = true;
        for (const g of q.groups) {
          if (!g || typeof g !== 'object' || !isNonEmptyStr(g.id) || !isNonEmptyStr(g.label) || !Array.isArray(g.answers)) {
            fail('classify group requires id, label, and answers array');
            groupSchemaOk = false;
            continue;
          }
          for (const a of g.answers) {
            if (!itemCounts.has(a)) fail(`classify group "${g.id}" answer "${a}" not found in q.items`);
            assignedCounts.set(a, (assignedCounts.get(a) || 0) + 1);
            totalAssigned++;
          }
        }
        if (groupSchemaOk) {
          let multisetMatch = totalAssigned === q.items.length;
          if (multisetMatch) {
            for (const [it, cnt] of itemCounts.entries()) {
              if (assignedCounts.get(it) !== cnt) {
                multisetMatch = false;
                break;
              }
            }
          }
          if (!multisetMatch) {
            fail('classify groups answers multiset must equal q.items (every item assigned exactly once)');
          }
        }
      }
      break;
    }
    case 'rounding_table': {
      const headersOk = Array.isArray(q.headers) && q.headers.length >= 2 && q.headers.every(isNonEmptyStr);
      const rowsOk = Array.isArray(q.rows) && q.rows.length >= 1;
      if (!headersOk) fail('rounding_table requires >= 2 headers');
      if (!rowsOk) fail('rounding_table requires >= 1 row');
      if (!headersOk || !rowsOk) break;
      for (const r of q.rows) {
        if (!r || typeof r !== 'object' || !isNonEmptyStr(r.label) || !Array.isArray(r.answers) || r.answers.length !== q.headers.length - 1 || !r.answers.every(isScalarAnswer)) {
          fail('rounding_table row requires label and answers matching headers.length - 1');
        }
      }
      break;
    }
    case 'range_number': {
      if (!isFiniteNum(q.min_val) || !isFiniteNum(q.max_val) || q.min_val > q.max_val) {
        fail('range_number requires finite min_val <= max_val');
      } else if (!isScalarAnswer(q.exact)) {
        fail('range_number requires scalar q.exact');
      } else {
        const ex = Number(normNumStr(q.exact));
        if (Number.isNaN(ex) || ex < q.min_val || ex > q.max_val) {
          fail(`range_number q.exact "${q.exact}" must lie within [${q.min_val}, ${q.max_val}]`);
        }
      }
      break;
    }
    case 'range_set': {
      if (!isFiniteNum(q.min_val) || !isFiniteNum(q.max_val) || q.min_val > q.max_val) {
        fail('range_set requires finite min_val <= max_val');
      }
      if (!Number.isInteger(q.count) || q.count < 1) fail('range_set requires integer count >= 1');
      if (!Array.isArray(q.sample) || q.sample.length !== q.count || !q.sample.every(isScalarAnswer)) {
        fail('range_set requires q.sample matching q.count');
      }
      break;
    }
    case 'equation_unknown': {
      if (!Array.isArray(q.eq_options) || q.eq_options.length < 2 || !q.eq_options.every(isNonEmptyStr)) {
        fail('equation_unknown requires >= 2 eq_options');
      } else if (!isNonEmptyStr(q.eq_answer) || !q.eq_options.includes(q.eq_answer)) {
        fail('equation_unknown eq_answer must be in eq_options');
      }
      if (!isScalarAnswer(q.val_answer)) fail('equation_unknown requires scalar val_answer');
      break;
    }
    case 'multi_number': {
      if (!Array.isArray(q.fields) || q.fields.length < 1) {
        fail('multi_number requires >= 1 field');
        break;
      }
      for (const f of q.fields) {
        if (!f || typeof f !== 'object' || !isNonEmptyStr(f.label) || !isScalarAnswer(f.answer)) {
          fail('multi_number field requires label and scalar answer');
        }
      }
      break;
    }
    case 'choice_and_proof': {
      if (!Array.isArray(q.fields) || q.fields.length < 1) {
        fail('choice_and_proof requires >= 1 field');
      } else {
        for (const f of q.fields) {
          if (!f || typeof f !== 'object' || !isNonEmptyStr(f.label) || !isScalarAnswer(f.answer)) {
            fail('choice_and_proof field requires label and scalar answer');
          }
        }
      }
      if (!Array.isArray(q.options) || q.options.length < 2 || !q.options.every(isNonEmptyStr)) {
        fail('choice_and_proof requires >= 2 options');
      } else if (!isNonEmptyStr(q.choice_answer) || !q.options.includes(q.choice_answer)) {
        fail('choice_and_proof choice_answer must be in options');
      }
      break;
    }
    // 9 new Engine v2 question types
    case 'matching': {
      const leftOk = Array.isArray(q.left) && q.left.length >= 2 && q.left.every(isNonEmptyStr);
      const rightOk = Array.isArray(q.right) && q.right.length >= 2 && q.right.every(isNonEmptyStr);
      if (!leftOk) fail('matching requires q.left with >= 2 non-empty strings');
      if (!rightOk) fail('matching requires q.right with >= 2 non-empty strings');
      if (!leftOk || !rightOk) break;
      if (Array.isArray(q.answers)) {
        if (q.answers.length !== q.left.length || !q.answers.every(ri => Number.isInteger(ri) && ri >= 0 && ri < q.right.length)) {
          fail('matching array q.answers must have length left.length with valid right indices');
        } else if (new Set(q.answers).size !== q.left.length) {
          fail('matching array q.answers must assign distinct right indices');
        }
      } else if (q.answers && typeof q.answers === 'object') {
        const assignedRight = [];
        let allValid = true;
        for (let li = 0; li < q.left.length; li++) {
          const ri = q.answers[String(li)];
          if (!Number.isInteger(ri) || ri < 0 || ri >= q.right.length) {
            fail(`matching object q.answers["${li}"] must be a valid right index`);
            allValid = false;
          } else {
            assignedRight.push(ri);
          }
        }
        if (allValid && new Set(assignedRight).size !== q.left.length) {
          fail('matching object q.answers must assign distinct right indices');
        }
      } else {
        fail('matching requires q.answers array or object map');
      }
      break;
    }
    case 'word_bank': {
      if (!Array.isArray(q.bank) || q.bank.length < 1 || !q.bank.every(isNonEmptyStr)) {
        fail('word_bank requires non-empty q.bank string array');
        break;
      }
      const normBank = s => (q.case_sensitive ? String(s).trim() : String(s).trim().toLowerCase());
      const bankCounts = new Map();
      for (const b of q.bank) {
        const nb = normBank(b);
        bankCounts.set(nb, (bankCounts.get(nb) || 0) + 1);
      }
      let expectedAns = null;
      if (Array.isArray(q.items) && q.items.length >= 1) {
        if (!q.items.every(it => it && typeof it === 'object' && isNonEmptyStr(it.answer))) {
          fail('word_bank q.items entries must have non-empty answer');
        } else {
          expectedAns = q.items.map(it => it.answer);
        }
      } else if (isNonEmptyStr(q.text_template) && Array.isArray(q.answers) && q.answers.length >= 1 && q.answers.every(isNonEmptyStr)) {
        const blanks = (q.text_template.match(/_{3,}/g) || []).length;
        if (blanks !== q.answers.length) {
          fail(`word_bank text_template has ${blanks} blanks but answers has ${q.answers.length}`);
        } else {
          expectedAns = q.answers;
        }
      } else {
        fail('word_bank requires either q.items or (q.text_template + q.answers)');
      }
      if (expectedAns) {
        const reqCounts = new Map();
        for (const a of expectedAns) {
          const na = normBank(a);
          if (!bankCounts.has(na)) {
            fail(`word_bank answer "${a}" is not present in q.bank`);
          } else {
            reqCounts.set(na, (reqCounts.get(na) || 0) + 1);
          }
        }
        if (!q.allow_reuse) {
          for (const [tok, need] of reqCounts.entries()) {
            const avail = bankCounts.get(tok) || 0;
            if (need > avail) {
              fail(`word_bank token "${tok}" required ${need} times but q.bank only provides ${avail}`);
            }
          }
        }
      }
      break;
    }
    case 'inline_choice': {
      if (!Array.isArray(q.segments) || q.segments.length < 1) {
        fail('inline_choice requires non-empty q.segments');
        break;
      }
      let choiceBlanks = 0;
      for (const seg of q.segments) {
        if (typeof seg === 'string') continue;
        if (!seg || typeof seg !== 'object' || !Array.isArray(seg.options) || seg.options.length < 2 || !seg.options.every(isNonEmptyStr)) {
          fail('inline_choice object segment requires >= 2 non-empty string options');
          continue;
        }
        if (!isNonEmptyStr(seg.answer) || !seg.options.includes(seg.answer)) {
          fail(`inline_choice segment answer "${seg.answer}" must be in segment options`);
        }
        choiceBlanks++;
      }
      if (choiceBlanks < 1) fail('inline_choice requires at least 1 choice segment');
      break;
    }
    case 'multi_text': {
      if (!Array.isArray(q.fields) || q.fields.length < 1) {
        fail('multi_text requires >= 1 field');
        break;
      }
      for (const f of q.fields) {
        if (!f || !isNonEmptyStr(f.label)) {
          fail('multi_text field requires non-empty label');
          continue;
        }
        const hasAns = (Array.isArray(f.answers) && f.answers.length >= 1 && f.answers.every(isScalarAnswer)) || isScalarAnswer(f.answer);
        const hasKw = isValidKeywordGroups(f.accept_keywords);
        if (f.accept_keywords !== undefined && !hasKw) {
          fail('multi_text field accept_keywords must be valid keyword groups');
        }
        if (!hasAns && !hasKw) fail('multi_text field requires non-empty answers, answer, or accept_keywords');
      }
      break;
    }
    case 'data_table': {
      const headersOk = Array.isArray(q.headers) && q.headers.length >= 2 && q.headers.every(isNonEmptyStr);
      const rowsOk = Array.isArray(q.rows) && q.rows.length >= 1;
      if (!headersOk) fail('data_table requires >= 2 headers');
      if (!rowsOk) fail('data_table requires >= 1 row');
      if (!headersOk || !rowsOk) break;
      let editableCount = 0;
      for (const r of q.rows) {
        if (!r || typeof r !== 'object' || !Array.isArray(r.cells)) {
          fail('data_table row requires cells array');
          continue;
        }
        const expectedCols = r.label !== undefined ? q.headers.length - 1 : q.headers.length;
        if (r.cells.length !== expectedCols) {
          fail(`data_table row has ${r.cells.length} cells, expected ${expectedCols}`);
        }
        for (const c of r.cells) {
          if (!c || typeof c !== 'object') {
            fail('data_table cell must be an object');
            continue;
          }
          if (c.fixed !== undefined && c.fixed !== null) continue;
          const hasAns = (Array.isArray(c.answers) && c.answers.length >= 1 && c.answers.every(isScalarAnswer)) || isScalarAnswer(c.answer);
          const hasKw = isValidKeywordGroups(c.accept_keywords);
          if (c.accept_keywords !== undefined && !hasKw) {
            fail('data_table cell accept_keywords must be valid keyword groups');
          }
          if (!hasAns && !hasKw) {
            fail('data_table editable cell requires answers, answer, or accept_keywords');
          }
          editableCount++;
        }
      }
      if (editableCount < 1) fail('data_table requires at least 1 editable cell');
      break;
    }
    case 'shade_grid': {
      const total = (Number.isInteger(q.rows) && q.rows >= 1 && Number.isInteger(q.cols) && q.cols >= 1)
        ? q.rows * q.cols
        : (Number.isInteger(q.total) && q.total >= 2 ? q.total : 0);
      if (total < 2) fail('shade_grid requires valid rows*cols >= 2 or total >= 2');
      if (q.exact_cells !== undefined) {
        if (!Array.isArray(q.exact_cells) || q.exact_cells.length < 1 || !q.exact_cells.every(i => Number.isInteger(i) && i >= 0 && i < total)) {
          fail('shade_grid exact_cells must be non-empty array of valid cell indices');
        } else {
          if (new Set(q.exact_cells).size !== q.exact_cells.length) {
            fail('shade_grid exact_cells indices must be unique');
          }
          if (q.exact_cells.length > total) {
            fail(`shade_grid exact_cells length (${q.exact_cells.length}) exceeds total cells (${total})`);
          }
        }
        if (q.target !== undefined && (!Array.isArray(q.exact_cells) || q.target !== q.exact_cells.length)) {
          fail('shade_grid target must match exact_cells.length when both are provided');
        }
      } else if (!Number.isInteger(q.target) || q.target < 1 || q.target > total) {
        fail(`shade_grid target must be integer in 1..${total}`);
      }
      if (q.cell_labels !== undefined && (!Array.isArray(q.cell_labels) || q.cell_labels.length !== total)) {
        fail('shade_grid cell_labels length must equal total cells');
      }
      break;
    }
    case 'multi_select': {
      if (!Array.isArray(q.options) || q.options.length < 2 || !q.options.every(isValidOptionItem)) {
        fail('multi_select requires q.options with >= 2 valid items');
      } else {
        const vals = q.options.map(getOptVal);
        if (!Array.isArray(q.answers) || q.answers.length < 1 || !q.answers.every(a => isNonEmptyStr(a) && vals.includes(a))) {
          fail('multi_select requires non-empty q.answers all present in q.options');
        }
      }
      break;
    }
    case 'true_false_group': {
      if (!Array.isArray(q.statements) || q.statements.length < 1) {
        fail('true_false_group requires >= 1 statement');
      } else {
        for (const st of q.statements) {
          if (!st || typeof st !== 'object' || !isNonEmptyStr(st.text) || typeof st.answer !== 'boolean') {
            fail('true_false_group statement requires non-empty text and boolean answer');
          }
        }
      }
      if (q.labels !== undefined && (!Array.isArray(q.labels) || q.labels.length !== 2 || !q.labels.every(isNonEmptyStr))) {
        fail('true_false_group labels must be 2 non-empty strings');
      }
      break;
    }
    case 'guided_writing': {
      if (!isNonEmptyStr(q.model_answer)) fail('guided_writing requires non-empty model_answer');
      if (q.cues !== undefined && (!Array.isArray(q.cues) || !q.cues.every(isNonEmptyStr))) {
        fail('guided_writing cues must be an array of non-empty strings');
      }
      if (q.min_chars !== undefined && (!Number.isInteger(q.min_chars) || q.min_chars < 1)) {
        fail('guided_writing min_chars must be integer >= 1');
      }
      if (q.required_keywords !== undefined) {
        const kwOk = Array.isArray(q.required_keywords) && q.required_keywords.every(
          k => isNonEmptyStr(k) || (Array.isArray(k) && k.length > 0 && k.every(isNonEmptyStr))
        );
        if (!kwOk) fail('guided_writing required_keywords must be strings or non-empty string arrays');
      }
      break;
    }
  }
  return errors;
}

function validateQuestion(q, rel = 'inline') {
  return validateQuestionErrors(q, rel);
}

function auditHtmlContent(html, relLabel, isTeacher) {
  const errors = [];
  const scripts = [...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)];
  scripts.forEach((m, i) => {
    try {
      new vm.Script(m[1], { filename: `${relLabel}#script${i}` });
    } catch (err) {
      errors.push(`JS syntax error in ${relLabel}: ${err.message}`);
    }
  });

  if (!isTeacher) {
    for (const term of FORBIDDEN_IN_STUDENT) {
      if (html.includes(term)) {
        errors.push(`Student file ${relLabel} contains forbidden teacher token: ${term}`);
      }
    }
  }

  let pageCount = 0;
  let qCount = 0;
  const dm = html.match(/const DATA = (\{[\s\S]*?\});\n/);
  if (dm) {
    let data = null;
    try {
      data = JSON.parse(dm[1]);
    } catch (err) {
      errors.push(`Invalid JSON payload in ${relLabel}: ${err.message}`);
    }
    if (data) {
      if (!Array.isArray(data.pages) || data.pages.length === 0) {
        errors.push(`${relLabel}: data.pages must be a non-empty array`);
      } else {
        pageCount = data.pages.length;
        const ids = new Set();
        for (const p of data.pages) {
          if (!Array.isArray(p.sections)) {
            errors.push(`${relLabel}: page ${p && p.page} missing sections array`);
            continue;
          }
          for (const s of p.sections) {
            if (!Array.isArray(s.questions)) {
              errors.push(`${relLabel}: section ${s && s.code} missing questions array`);
              continue;
            }
            for (const q of s.questions) {
              const qErrs = validateQuestionErrors(q, relLabel);
              errors.push(...qErrs);
              if (q && q.id) {
                if (ids.has(q.id)) {
                  errors.push(`Duplicate QID ${q.id} in ${relLabel}`);
                } else {
                  ids.add(q.id);
                }
              }
            }
          }
        }
        qCount = ids.size;
      }
    }
  }

  return { ok: errors.length === 0, errors, pageCount, qCount, isCompiled: Boolean(dm) };
}

function auditHtmlFile(fullPath, relLabel, isTeacher) {
  const html = fs.readFileSync(fullPath, 'utf8');
  const res = auditHtmlContent(html, relLabel, isTeacher);
  if (!res.ok) {
    for (const e of res.errors) console.error(`[FAIL] ${e}`);
    process.exit(1);
  }
  if (res.isCompiled) {
    console.log(`  [OK] ${relLabel} (${isTeacher ? 'TEACHER' : 'STUDENT'}, ${res.pageCount}p, ${res.qCount}q)`);
    return res.qCount;
  }
  console.log(`  [OK] ${relLabel} (${isTeacher ? 'TEACHER' : 'STUDENT'})`);
  return 0;
}

function walkHtml(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (
      entry.name.startsWith('.') ||
      entry.name === 'scripts' ||
      entry.name === 'tests' ||
      entry.name === 'node_modules'
    ) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkHtml(full, out);
    else if (entry.name.endsWith('.html')) out.push(path.relative(ROOT, full));
  }
  return out;
}

function runCli() {
  // Optional single-file CLI mode: node scripts/audit_all.js --check-html <path> [--teacher]
  const args = process.argv.slice(2);
  const checkIdx = args.indexOf('--check-html');
  if (checkIdx !== -1) {
    const target = args[checkIdx + 1];
    if (!target || !fs.existsSync(target)) {
      console.error(`[FAIL] --check-html file not found: ${target}`);
      process.exit(1);
    }
    const isTeacher = args.includes('--teacher');
    const qCount = auditHtmlFile(path.resolve(target), target, isTeacher);
    console.log(`[SINGLE FILE AUDIT PASSED] ${target} (${isTeacher ? 'TEACHER' : 'STUDENT'}, ${qCount}q)`);
    process.exit(0);
  }

  const htmlFiles = walkHtml(ROOT).sort();
  console.log(`Auditing ${htmlFiles.length} HTML files...`);

  let totalQuestions = 0;

  for (const rel of htmlFiles) {
    const full = path.join(ROOT, rel);
    const isTeacher = rel === 'index.html' || rel.startsWith('lessons/teacher/');
    const qCount = auditHtmlFile(full, rel, isTeacher);
    if (!isTeacher) totalQuestions += qCount;
  }

  // Verify Teacher catalog
  const sb1 = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROOT, 'assets/curriculum-data.js'), 'utf8'), sb1);
  for (const item of sb1.window.CWTC_CATALOG.interactive) {
    for (const k of ['href', 'teacherHref']) {
      if (!fs.existsSync(path.join(ROOT, item[k]))) {
        console.error(`[FAIL] Missing file referenced in curriculum-data.js: ${item[k]}`);
        process.exit(1);
      }
    }
  }

  // Verify Student catalog (raw forbidden tokens + structural check + href existence)
  const studentCatPath = path.join(ROOT, 'assets/student-catalog.js');
  const studentCatRaw = fs.readFileSync(studentCatPath, 'utf8');
  for (const term of FORBIDDEN_IN_STUDENT_CATALOG) {
    if (studentCatRaw.includes(term)) {
      console.error(`[FAIL] student-catalog.js leaks teacher token: ${term}`);
      process.exit(1);
    }
  }
  const sb2 = { window: {} };
  vm.runInNewContext(studentCatRaw, sb2);
  const studentCatalog = sb2.window.CWTC_STUDENT_CATALOG;
  if (!studentCatalog || typeof studentCatalog !== 'object') {
    console.error('[FAIL] student-catalog.js did not define window.CWTC_STUDENT_CATALOG');
    process.exit(1);
  }
  if (studentCatalog.sources !== undefined) {
    console.error('[FAIL] student-catalog.js leaks CWTC_STUDENT_CATALOG.sources');
    process.exit(1);
  }
  if (Array.isArray(studentCatalog.interactive)) {
    for (const item of studentCatalog.interactive) {
      if (!item.href || !fs.existsSync(path.join(ROOT, item.href))) {
        console.error(`[FAIL] Missing file referenced in student-catalog.js: ${item.href}`);
        process.exit(1);
      }
    }
  }

  console.log(`\n[ALL AUDITS PASSED] ${htmlFiles.length} HTML files verified, ${totalQuestions} compiled interactive questions (Student + Teacher editions strictly isolated).`);
}

if (require.main === module) {
  runCli();
}

module.exports = {
  VALID_QUESTION_TYPES,
  FORBIDDEN_IN_STUDENT,
  FORBIDDEN_IN_STUDENT_CATALOG,
  validateQuestion,
  auditHtmlContent,
  auditHtmlFile,
  walkHtml,
};
