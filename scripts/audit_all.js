// Strict automated audit: JS syntax, unique question IDs, catalog integrity, and Student Edition security
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = '/home/antigravity/cwtc-primary-interactive';

function walkHtml(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || entry.name === 'scripts') continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkHtml(full, out);
    else if (entry.name.endsWith('.html')) out.push(path.relative(ROOT, full));
  }
  return out;
}

const htmlFiles = walkHtml(ROOT).sort();
console.log(`Auditing ${htmlFiles.length} HTML files...`);

const FORBIDDEN_IN_STUDENT = [
  'id="btn-teacher"',
  'toggleTeacher',
  'fillCurrentPageAnswers',
  '一键填入本页答案',
  '教师模式',
  'teacherHref',
  'lessons/teacher/',
];

let totalQuestions = 0;

for (const rel of htmlFiles) {
  const full = path.join(ROOT, rel);
  const html = fs.readFileSync(full, 'utf8');
  const scripts = [...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)];
  scripts.forEach((m, i) => {
    try {
      new vm.Script(m[1], { filename: `${rel}#script${i}` });
    } catch (err) {
      console.error(`[FAIL] JS syntax error in ${rel}:`, err.message);
      process.exit(1);
    }
  });

  const isTeacher = rel === 'index.html' || rel.startsWith('lessons/teacher/');
  if (!isTeacher) {
    for (const term of FORBIDDEN_IN_STUDENT) {
      if (html.includes(term)) {
        console.error(`[FAIL] Student file ${rel} contains forbidden teacher token: ${term}`);
        process.exit(1);
      }
    }
  }

  // If compiled workbook, verify unique IDs
  const dm = html.match(/const DATA = (\{[\s\S]*?\});\n/);
  if (dm) {
    const data = JSON.parse(dm[1]);
    const ids = new Set();
    for (const p of data.pages) {
      for (const s of p.sections) {
        for (const q of s.questions) {
          if (ids.has(q.id)) {
            console.error(`[FAIL] Duplicate QID ${q.id} in ${rel}`);
            process.exit(1);
          }
          ids.add(q.id);
        }
      }
    }
    if (!isTeacher) totalQuestions += ids.size;
    console.log(`  [OK] ${rel} (${isTeacher ? 'TEACHER' : 'STUDENT'}, ${data.pages.length}p, ${ids.size}q)`);
  } else {
    console.log(`  [OK] ${rel} (${isTeacher ? 'TEACHER' : 'STUDENT'})`);
  }
}

// Verify catalogs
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

const studentCatRaw = fs.readFileSync(path.join(ROOT, 'assets/student-catalog.js'), 'utf8');
for (const term of ['teacherHref', 'driveUrl', 'lessons/teacher/']) {
  if (studentCatRaw.includes(term)) {
    console.error(`[FAIL] student-catalog.js leaks teacher token: ${term}`);
    process.exit(1);
  }
}
console.log(`\n[ALL AUDITS PASSED] ${htmlFiles.length} HTML files verified, ${totalQuestions} compiled interactive questions (Student + Teacher editions strictly isolated).`);
