import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {createRequire} from 'node:module';
import {validateBatchDossier,validateBatchProfile,validateOriginalReport,createInstitutionLedger,loadResearch} from '../scripts/validate-research.mjs';
const require=createRequire(import.meta.url),R=require('../assets/research-core.js');
const read=p=>JSON.parse(fs.readFileSync(new URL('../'+p,import.meta.url),'utf8'));
const dossiers=['01-13','14-25'].flatMap(n=>read(`data/batch01-dossiers-${n}.json`));
const profiles=['01-13','14-25'].flatMap(n=>read(`data/batch01-institutions-${n}.json`));
const institutions=read('data/institutions.json'),disciplines=read('data/disciplines.json');
const known=new Set(disciplines.map(d=>d.id)),knownInstitutions=new Set(institutions.map(i=>i.id));
const report=read('reports/original-reproductions.json');

test('B01 exactly covers the fixed first 25 ranked institutions',()=>{
  const expected=new Set(institutions.slice(0,25).map(i=>i.id));
  assert.equal(dossiers.length,25);assert.equal(profiles.length,25);
  assert.deepEqual(new Set(dossiers.map(d=>d.institutionKey)),expected);
  assert.deepEqual(new Set(profiles.map(p=>p.institutionId)),expected);
  for(const d of dossiers)validateBatchDossier(d,known,knownInstitutions);
  for(const p of profiles)validateBatchProfile(p,dossiers,institutions);
});
test('B01 supplemental coverage cannot inflate the 40 primary disciplines',()=>{
  const d=structuredClone(dossiers[0]);d.primaryDisciplineId=d.focusDisciplineId;
  assert.throws(()=>validateBatchDossier(d,known,knownInstitutions),/batch dossier identity/);
});
test('Each institution profile must reference its own sourced dossier',()=>{
  const p=structuredClone(profiles[0]);p.dossierIds=[dossiers.find(d=>d.institutionKey!==p.institutionId).id];
  assert.throws(()=>validateBatchProfile(p,dossiers,institutions),/own institution dossier/);
});
test('Batch derivations cannot cite nonexistent evidence',()=>{
  const d=structuredClone(dossiers[0]);d.derivation[0].sourceIds=['not-a-source'];
  assert.throws(()=>validateBatchDossier(d,known,knownInstitutions),/batch derivation/);
});
test('A scoped review does not imply whole-institution research is complete',()=>{
  const ledger=createInstitutionLedger(institutions,dossiers,profiles);
  assert.equal(ledger.filter(i=>i.scopedProfileComplete).length,25);
  assert.ok(ledger.every(i=>i.fullInstitutionReviewComplete===false));
  assert.ok(ledger.slice(0,25).every(i=>i.status==='scoped-profile-complete'&&i.disciplineIds.length));
});
test('Published original results require current data and execution source hashes',()=>{
  validateOriginalReport(report,knownInstitutions);
  for(const key of ['dataSources','localCode']){
    const stale=structuredClone(report);stale.records[0][key][0].sha256='0'.repeat(64);
    assert.throws(()=>validateOriginalReport(stale,knownInstitutions),/Stale original/);
  }
});
test('Failed checks cannot be published as a reproduced original result',()=>{
  const failed=structuredClone(report),r=failed.records.find(r=>r.status==='partial-original-result-reproduced');
  assert.ok(r);r.checks[Object.keys(r.checks)[0]]=false;
  assert.throws(()=>validateOriginalReport(failed,knownInstitutions),/cannot pass/);
});
test('Batch and original-result metadata survive the website and text exports',()=>{
  const data=loadResearch(disciplines,institutions);
  assert.equal(data.researchDossiers.length,77+data.globalCollections.reduce((sum,c)=>sum+c.count,0));
  assert.equal(data.researchDossiers.filter(d=>d.primaryDisciplineId).length,40);
  assert.equal(data.researchBatches[0].scopedProfiles,25);
  for(const r of report.records){const md=R.originalMarkdown([r]);assert.ok(md.includes(r.target.locator));assert.ok(md.includes(r.limitations));assert.ok(md.includes(r.dataSources[0].sha256));assert.ok(md.includes(r.sourceCode.revision));assert.ok(md.includes(r.environment.python));assert.ok(md.includes(r.environment.numpy));assert.ok(md.includes(JSON.stringify(r.environment,null,2)));}
  const linked=data.researchDossiers.filter(d=>d.originalReproductionIds.length);
  assert.ok(linked.length);
  for(const d of linked){const runs=R.originalRuns(d,data.originalReproductions);assert.match(R.markdown(d,data.practiceResults,data.originalReproductions),/部分原始結果重現/);assert.match(R.lineDraft(d,data.practiceResults,data.originalReproductions),runs.some(r=>r.status==='partial-original-result-reproduced')?/限於指定圖表或數值/:/尚未重現指定原文目標/);}
});
