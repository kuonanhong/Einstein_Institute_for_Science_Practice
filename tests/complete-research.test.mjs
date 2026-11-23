import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {createRequire} from 'node:module';
import {validatePrimaryDossier,validatePracticeReport,createInstitutionLedger} from '../scripts/validate-research.mjs';
const require=createRequire(import.meta.url),R=require('../assets/research-core.js');
const read=name=>JSON.parse(fs.readFileSync(new URL('../'+name,import.meta.url),'utf8'));
const dossiers=['math-physics','materials-earth','life-computation'].flatMap(n=>read(`data/complete-${n}.json`));
const disciplines=read('data/disciplines.json'),institutions=read('data/institutions.json');
const ids=new Set(disciplines.map(d=>d.id)),institutionIds=new Set(institutions.map(i=>i.id));
const report=read('reports/practice-results.json');
const sample=()=>structuredClone(dossiers.find(d=>d.primaryDisciplineId==='C06'));

test('40 學門各有唯一專題；旁及學門不冒充專屬覆蓋',()=>{
  assert.equal(dossiers.length,40);
  assert.deepEqual(new Set(dossiers.map(d=>d.primaryDisciplineId)),ids);
  for(const d of dossiers)validatePrimaryDossier(d,ids,institutionIds);
});
test('主要學門必須同時存在於該篇的學門關係',()=>{
  const d=sample();d.disciplineIds=d.disciplineIds.filter(id=>id!==d.primaryDisciplineId);
  assert.throws(()=>validatePrimaryDossier(d,ids,institutionIds),/invalid primary discipline/);
});
test('排名機構與作者隸屬必須有可追溯來源',()=>{
  const d=sample();d.institutionLinks[0].sourceIds=['nonexistent'];
  assert.throws(()=>validatePrimaryDossier(d,ids,institutionIds),/affiliation must cite existing evidence/);
  const unknown=sample();unknown.institutionIds=['ni2026-999'];
  assert.throws(()=>validatePrimaryDossier(unknown,ids,institutionIds),/unknown ranked institution/);
});
test('核心推導不能缺少假設或使用未收錄的來源',()=>{
  for(const change of [d=>d.derivation[0].assumptions='',d=>d.derivation[0].sourceIds=['missing']]){
    const d=sample();change(d);
    assert.throws(()=>validatePrimaryDossier(d,ids,institutionIds),/incomplete or unreferenced derivation/);
  }
});
test('已執行的 40 份報告與目前程式雜湊一致',()=>{
  assert.doesNotThrow(()=>validatePracticeReport(report,dossiers));
});
test('舊程式雜湊與失敗檢查不能被當成通過結果發布',()=>{
  const stale=structuredClone(report);stale.records[0].sha256='0'.repeat(64);
  assert.throws(()=>validatePracticeReport(stale,dossiers),/stale benchmark source hash/);
  const failed=structuredClone(report);const key=Object.keys(failed.records[0].checks)[0];failed.records[0].checks[key]=false;
  assert.throws(()=>validatePracticeReport(failed,dossiers),/benchmark checks failed/);
});
test('實作報告不得用重複紀錄補足 40 個學門',()=>{
  const repeated=structuredClone(report);repeated.records[1]=structuredClone(repeated.records[0]);
  assert.throws(()=>validatePracticeReport(repeated,dossiers),/Duplicate benchmark record/);
});
test('機構證據帳冊完整保留 500 家，已有專題不等同全機構完成',()=>{
  const before=structuredClone(institutions),ledger=createInstitutionLedger(institutions,dossiers);
  assert.equal(ledger.length,500);
  assert.deepEqual(ledger.map(i=>i.rank),Array.from({length:500},(_,n)=>n+1));
  assert.equal(new Set(ledger.map(i=>i.batch)).size,20);
  assert.ok(ledger.some(i=>i.dossierIds.length));assert.ok(ledger.some(i=>!i.dossierIds.length));
  for(const i of ledger){assert.equal(i.fullInstitutionReviewComplete,false);assert.equal(i.status,i.dossierIds.length?'topic-evidence-linked':'queued');for(const e of i.evidence)assert.ok(e.sources.length);}
  assert.deepEqual(institutions,before,'Original ranking snapshot must not be changed');
});
test('研究 Markdown 保留每一步推導、機構證據與實際執行限制',()=>{
  for(const d of dossiers){const text=R.markdown(d,report),r=report.records.find(r=>r.disciplineId===d.primaryDisciplineId);for(const step of d.derivation){assert.ok(text.includes(step.equation));assert.ok(text.includes(step.reason));}assert.ok(text.includes(r.sha256));assert.ok(text.includes(r.limitations));assert.ok(text.includes(d.reproduction.artifact));assert.ok(text.includes('原始論文的完整實驗／證明未因此視為已重現'));}
});
test('LINE 摘要以執行報告判定縮小基準狀態，仍保留原論文限制',()=>{
  for(const d of dossiers){const text=R.lineDraft(d,report);assert.match(text,/縮小模型基準已執行/);assert.match(text,/原論文完整重現尚未完成/);assert.ok(text.includes(d.results[0].limits));assert.match(R.lineDraft(d),/重現任務尚未執行/);}
});
