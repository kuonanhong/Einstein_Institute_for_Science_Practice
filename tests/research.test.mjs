import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { validateDossier } from '../scripts/validate-research.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const readJson = file => JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
const require = createRequire(import.meta.url);
const ResearchCore = require('../assets/research-core.js');
const disciplineIds = new Set(readJson('data/disciplines.json').map(d => d.id));
const frontierFiles = fs.readdirSync(path.join(root, 'data'))
  .filter(name => /^frontier-.*\.json$/.test(name)).sort();
const dossiers = frontierFiles.flatMap(file => readJson(`data/${file}`));
const sample = dossiers.find(d => d.id === 'F-MIT-01');
const copy = () => structuredClone(sample);

// Exercise publication and provenance contracts against the actual data shipped to readers.
test('所有前沿研究資料皆符合證據、學門與重現計畫的驗證規則', () => {
  assert.ok(frontierFiles.length > 0, 'No frontier data files were discovered');
  assert.ok(dossiers.length > 0, 'No research dossiers were loaded');
  assert.ok(sample, 'The MIT reference dossier is missing');
  assert.equal(new Set(dossiers.map(d => d.id)).size, dossiers.length, 'Dossier IDs must be unique across files');
  for (const dossier of dossiers) {
    assert.doesNotThrow(() => validateDossier(dossier, disciplineIds), dossier.id);
  }
});

test('原始論文及預印本不得省略出版年份或用 null 取代', () => {
  for (const sourceType of ['paper', 'preprint']) {
    for (const missing of ['null', 'omitted']) {
      const dossier = copy();
      const source = dossier.sources.find(s => ['paper', 'preprint'].includes(s.type));
      source.type = sourceType;
      if (missing === 'null') source.year = null;
      else delete source.year;
      assert.throws(
        () => validateDossier(dossier, disciplineIds),
        /paper year required|invalid publication year/,
        `${sourceType} with ${missing} publication year must be rejected`
      );
    }
  }
});

test('標為作者提出的未解問題必須引用可追溯來源', () => {
  const dossier = copy();
  const question = dossier.openQuestions.find(q => q.kind === 'author-stated');
  assert.ok(question, 'Fixture needs an author-stated question');
  question.sourceIds = [];
  assert.throws(() => validateDossier(dossier, disciplineIds), /author-stated question needs source/);
});

test('結果混入不存在的來源 ID 時拒絕整份導讀', () => {
  const dossier = copy();
  dossier.results[0].sourceIds.push('SOURCE-THAT-DOES-NOT-EXIST');
  assert.throws(() => validateDossier(dossier, disciplineIds), /result cites missing source/);
});

test('機構關係不能省略或只有空白，避免把合著誤當機構獨立成果', () => {
  for (const missing of ['omitted', 'blank']) {
    const dossier = copy();
    if (missing === 'omitted') delete dossier.institutionRelation;
    else dossier.institutionRelation = '  \n  ';
    assert.throws(() => validateDossier(dossier, disciplineIds), /missing institutionRelation/);
  }
});

test('閱讀次序不得指向不存在的來源', () => {
  const dossier = copy();
  dossier.readingPath[0].sourceId = 'UNRESOLVED-READING-SOURCE';
  assert.throws(() => validateDossier(dossier, disciplineIds), /invalid reading path/);
});

test('同 DOI 的文獻合併為一筆，仍保留每個引用它的研究專題', () => {
  const original = sample.sources.find(s => s.doi);
  const input = [
    {
      id: 'DOSSIER-A',
      sources: [
        { ...original, id: 'A-PAPER', doi: '10.1234/SHARED.PAPER' },
        { ...original, id: 'A-PAPER-ALIAS', doi: 'https://doi.org/10.1234/shared.paper' }
      ]
    },
    {
      id: 'DOSSIER-B',
      sources: [
        { ...original, id: 'B-PAPER', doi: '10.1234/shared.paper' },
        { ...original, id: 'B-OTHER', doi: '10.1234/different.paper' }
      ]
    }
  ];
  const before = structuredClone(input);
  const literature = ResearchCore.literature(input);
  assert.equal(literature.length, 2);
  const shared = literature.find(s => s.dossierIds.includes('DOSSIER-A'));
  assert.deepEqual(new Set(shared.dossierIds), new Set(['DOSSIER-A', 'DOSSIER-B']));
  assert.equal(shared.dossierIds.length, 2, 'Repeated aliases within one dossier must not repeat its ID');
  const distinct = literature.find(s => s.doi === '10.1234/different.paper');
  assert.deepEqual(distinct.dossierIds, ['DOSSIER-B']);
  assert.deepEqual(input, before, 'Collecting references must not mutate the source dossiers');
});

test('同 DOI 去重仍保留不同原文版本與查閱紀錄', () => {
  const s=sample.sources.find(s=>s.doi);
  const rows=ResearchCore.literature([{id:'V1',sources:[{...s,url:'https://arxiv.org/abs/1234.56789v1',year:2024,status:'v1'}]},{id:'V2',sources:[{...s,url:'https://arxiv.org/abs/1234.56789v2',year:2025,status:'v2'}]}]);
  assert.equal(rows.length,1);
  assert.equal(rows[0].variants.length,2);
  assert.deepEqual(rows[0].variants.map(v=>v.status),['v1','v2']);
  assert.deepEqual(rows[0].variants[1].dossierIds,['V2']);
});

test('Markdown 保留機構關係、每項證據限制與閱讀範圍', () => {
  for (const dossier of dossiers) {
    const markdown = ResearchCore.markdown(dossier);
    for (const value of [dossier.title, dossier.institutionRelation, dossier.status, dossier.checkedOn]) {
      assert.ok(markdown.includes(value), `${dossier.id}: missing ${value}`);
    }
    for (const result of dossier.results) {
      assert.ok(markdown.includes(result.claim), `${dossier.id}: missing result`);
      assert.ok(markdown.includes(result.limits), `${dossier.id}: missing evidence limitation`);
      assert.ok(markdown.includes(result.evidenceLevel), `${dossier.id}: missing reading scope`);
    }
    assert.ok(markdown.includes(dossier.reproduction.scope));
    assert.ok(markdown.includes(dossier.reproduction.expectedOutcome));
  }
});

test('Markdown 明確區分作者問題和編輯提案，並保留可追溯來源', () => {
  const markdown = ResearchCore.markdown(sample);
  for (const question of sample.openQuestions) {
    const classification = question.kind === 'author-stated' ? '來源提出' : '編輯延伸提案';
    assert.ok(markdown.includes(`${question.question}（${classification}）`));
  }
  assert.match(markdown, /編輯延伸提案/);
  assert.match(markdown, /來源提出/);
  for (const source of sample.sources) {
    for (const value of [source.title, source.url, source.status, source.verificationScope]) {
      assert.ok(markdown.includes(value), `Source ${source.id} lost ${value}`);
    }
    if (source.doi) assert.ok(markdown.includes(source.doi));
  }
  for (const entry of sample.readingPath) assert.ok(markdown.includes(entry.purpose));
});

test('LINE 草稿優先引用原始論文，保留結果限制及尚未重現的狀態', () => {
  for (const original of dossiers) {
    const dossier = structuredClone(original);
    // Put an institutional news item first to catch accidental substitution of publicity for the paper.
    dossier.sources.sort((a, b) => Number(b.type === 'institution') - Number(a.type === 'institution'));
    const paper = dossier.sources.find(s => ['paper', 'preprint'].includes(s.type));
    const line = ResearchCore.lineDraft(dossier);
    for (const value of [paper.title, paper.url, String(paper.year), paper.status, dossier.researchQuestion, dossier.institutionRelation, dossier.results[0].limits]) {
      assert.ok(line.includes(value), `${dossier.id}: LINE draft lost ${value}`);
    }
    assert.match(line, /重現任務尚未執行/);
    assert.match(line, /@530pgchc/);
  }
});
