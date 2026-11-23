import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const C = require('../assets/core.js');
const disciplines = [{ id: 'P01', name: '經典力學' }];
const institutions = [{ id: 'ni2026-019', name: 'Massachusetts Institute of Technology' }];
const makeNote = (overrides = {}) => ({
  id: 'note-1', title: '擺長與週期', disciplineId: 'P01', institutionId: 'ni2026-019',
  question: '週期比是否等於擺長比的平方根？', model: '小角度、無阻尼', method: '比較兩個擺長',
  evidence: '記錄 10 個週期', limits: '計時誤差', sourceUrl: 'https://ocw.mit.edu/',
  status: 'draft', updatedAt: '2026-11-15T06:00:00.000Z', ...overrides
});
const validate = notes => C.validateNotes({ schemaVersion: 1, notes }, disciplines, institutions);
const near = (actual, expected, tolerance = 1e-6) => assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} differs from ${expected} by more than ${tolerance}`);

test('單擺從指定角度、零初始角速度出發', () => {
  const model = C.pendulum(1, 8, 0.05, 0.3);
  assert.equal(model.points.length, 301);
  assert.deepEqual(model.points[0], { time_s: 0, angle_deg: 8 });
  const [a, b, c] = model.points;
  // Second-order forward derivative independently checks the release-from-rest condition.
  const dt = b.time_s - a.time_s;
  const initialVelocity = (-3 * a.angle_deg + 4 * b.angle_deg - c.angle_deg) / (2 * dt);
  near(initialVelocity, 0, 0.002);
  assert.equal(model.points.at(-1).time_s, 0.3);
  assert.ok(model.points.every(p => Number.isFinite(p.angle_deg)));
});

test('無阻尼單擺符合已知週期、相位與平方根尺度律', () => {
  const standardPeriod = 2 * Math.PI * Math.sqrt(1 / 9.80665);
  const model = C.pendulum(1, 8, 0, standardPeriod);
  near(model.period, standardPeriod, 1e-12);
  near(model.idealPeriod, standardPeriod, 1e-12);
  near(model.points[75].angle_deg, 0);
  near(model.points[150].angle_deg, -8);
  near(model.points[300].angle_deg, 8);
  near(C.pendulum(4, 8, 0).period / model.period, 2, 1e-12);
  near(C.pendulum(1, 4, 0).period, model.period, 1e-12);
});

test('欠阻尼延長週期，同相位峰值按指數衰減', () => {
  const beta = 0.2;
  const period = 2 * Math.PI / Math.sqrt(9.80665 - beta * beta);
  const model = C.pendulum(1, 8, beta, 2 * period);
  assert.ok(model.period > model.idealPeriod);
  near(model.points[150].angle_deg, 8 * Math.exp(-beta * period));
  near(model.points[300].angle_deg, 8 * Math.exp(-beta * 2 * period));
  assert.ok(Math.abs(model.points[300].angle_deg) < Math.abs(model.points[150].angle_deg));
});

test('單擺拒絕無效與非欠阻尼參數，零振幅保持靜止', () => {
  for (const args of [[0, 8, 0], [-1, 8, 0], [1, -1, 0], [1, 8, -1], [NaN, 8, 0], [1, Infinity, 0], [1, 8, 0, 0], [1, 8, Math.sqrt(9.80665)]]) {
    assert.throws(() => C.pendulum(...args));
  }
  assert.ok(C.pendulum(1, 0, 0.1).points.every(p => p.angle_deg === 0));
});

test('CSV 保留繁中、逗號、引號與欄位內換行', () => {
  const output = C.csv([{ title: '觀測,「甲」', description: '第一行\n第二行 "引文"', tags: ['物理', '數學'] }], ['title', 'description', 'tags']);
  assert.equal(output, '\uFEFF"title","description","tags"\r\n"觀測,「甲」","第一行\n第二行 ""引文""","物理 | 數學"');
});

test('CSV 的負數量測值仍為數字，不加文字前綴', () => {
  assert.equal(C.csv([{ angle_deg: -7.25, time_s: 0 }], ['angle_deg', 'time_s']), '\uFEFF"angle_deg","time_s"\r\n"-7.25","0"');
});

test('CSV 避免文字公式注入，包含可被試算表忽略的前導字元', () => {
  for (const payload of ['=1+1', '+SUM(A1)', '-1+2', '@SUM(A1)', '\t=1+1', '\r=1+1', '  =1+1']) {
    const record = C.csv([{ value: payload }], ['value']).split('\r\n').slice(1).join('\r\n');
    assert.ok(record.startsWith('"\''), `Unprotected formula-like string: ${JSON.stringify(payload)}`);
  }
});

test('JSON 備份可往返且僅保留允許欄位', () => {
  const original = makeNote();
  const document = JSON.parse(JSON.stringify({ schemaVersion: 1, notes: [{ ...original, unexpected: 'discard me', __proto__: { polluted: true } }] }));
  assert.deepEqual(C.validateNotes(document, disciplines, institutions), [original]);
  assert.equal({}.polluted, undefined);
  assert.deepEqual(validate([makeNote({ institutionId: '', sourceUrl: '' })])[0].institutionId, '');
});

test('備份拒絕錯誤版本、缺漏欄位與超量筆記', () => {
  assert.throws(() => C.validateNotes({ schemaVersion: 2, notes: [] }, disciplines, institutions));
  assert.throws(() => C.validateNotes({ schemaVersion: 1, notes: {} }, disciplines, institutions));
  assert.throws(() => validate([{ id: 'note-1', title: '缺漏' }]));
  assert.throws(() => validate([makeNote({ title: '   ' })]));
  assert.throws(() => validate([makeNote({ question: 'x'.repeat(50001) })]));
  assert.throws(() => validate(Array.from({ length: 5001 }, (_, i) => makeNote({ id: `note-${i}` }))));
});

test('備份拒絕未知學門、未知機構與不支援狀態', () => {
  assert.throws(() => validate([makeNote({ disciplineId: 'missing-discipline' })]), /未知學門/);
  assert.throws(() => validate([makeNote({ institutionId: 'missing-institution' })]), /未知機構/);
  assert.throws(() => validate([makeNote({ status: 'reviewed' })]), /狀態/);
});

test('備份拒絕重複與空白筆記 ID', () => {
  assert.throws(() => validate([makeNote(), makeNote({ title: '另外一則' })]), /ID/);
  assert.throws(() => validate([makeNote({ id: '' })]), /ID/);
  assert.throws(() => validate([makeNote({ id: '   ' })]), /ID/);
});

test('來源網址只允許 http(s)，阻擋腳本、資料 URI 與相對路徑', () => {
  for (const sourceUrl of ['javascript:alert(1)', 'data:text/html,<h1>test</h1>', 'file:///tmp/secret', '/relative', 'not a url']) {
    assert.equal(C.safeUrl(sourceUrl), '');
    assert.throws(() => validate([makeNote({ sourceUrl })]), /網址/);
  }
  assert.equal(C.safeUrl('https://ocw.mit.edu/'), 'https://ocw.mit.edu/');
  assert.equal(validate([makeNote({ sourceUrl: 'http://example.org/reference' })]).length, 1);
});

test('HTML 跳脫防止匯入筆記文字成為可執行標記', () => {
  assert.equal(C.esc('<img src=x onerror="alert(1)"> & \'text\''), '&lt;img src=x onerror=&quot;alert(1)&quot;&gt; &amp; &#39;text&#39;');
});

test('LINE 草稿保留所選學門的問題、方法與官方來源，不摻入其他學門來源', () => {
  const d = {
    id: 'P01', name: '經典力學', topics: ['牛頓定律', '能量', '振動', '角動量'],
    resourceIds: ['mechanics', 'oscillations'],
    practice: { question: '擺長如何改變週期？', method: '比較兩個擺長，重複測量。', deliverable: '原始數據與誤差表' }
  };
  const resources = [
    { id: 'unrelated', title: '無關來源', url: 'https://example.org/unrelated' },
    { id: 'mechanics', title: 'MIT Mechanics', url: 'https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/' },
    { id: 'oscillations', title: 'MIT Oscillations', url: 'https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/' }
  ];
  const text = C.lineDraft(d, resources);
  assert.ok(text.includes(d.practice.question));
  assert.ok(text.includes(d.practice.method));
  assert.ok(text.includes(d.practice.deliverable));
  assert.ok(text.includes(resources[1].url));
  assert.ok(text.includes(resources[2].url));
  assert.ok(!text.includes(resources[0].url));
  assert.match(text, /草稿/);
  assert.match(text, /仍需驗證/);
  assert.match(text, /@530pgchc/);
});

test('Markdown 匯出保留證據、限制、來源與個人狀態', () => {
  const n = makeNote({ status: 'reproduced' });
  const md = C.noteMarkdown(n, disciplines[0], institutions[0]);
  for (const value of [n.title, n.evidence, n.limits, n.sourceUrl, n.updatedAt]) assert.ok(md.includes(value));
  assert.match(md, /已重現（個人紀錄）/);
  assert.ok(!md.includes('已審閱'));
});
