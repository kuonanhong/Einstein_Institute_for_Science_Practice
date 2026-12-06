import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {validate} from '../scripts/validate.mjs';
import {validateGlobalDossier,validateSourceArchive} from '../scripts/validate-research.mjs';
const data=validate(),ds=data.researchDossiers.filter(d=>d.collectionId==='G01');
const known=new Set(data.disciplines.map(d=>d.id)),institutions=new Set(data.institutions.map(i=>i.id));
test('Global selection preserves named institutional coverage without changing rankings',()=>{
  assert.equal(ds.length,10);
  for(const key of ['ni2026-021','ni2026-025','ip-paris','ni2026-083','ni2026-105','ni2026-016','ni2026-094','ni2026-008','ni2026-006'])assert.ok(ds.some(d=>d.institutionKey===key),key);
  assert.equal(data.institutions.length,500);
  assert.ok(!data.institutions.some(i=>i.id==='ip-paris'));
  assert.equal(data.researchBatches[0].scopedProfiles,25);
  assert.ok(data.institutionLedger.every(i=>!i.fullInstitutionReviewComplete));
});
test('Global derivations and affiliations must retain their cited evidence',()=>{
  const d=structuredClone(ds[0]);d.derivation[0].sourceIds=['missing'];
  assert.throws(()=>validateGlobalDossier(d,known,institutions),/global derivation/);
  const wrong=structuredClone(ds[0]);wrong.primaryDisciplineId=wrong.focusDisciplineId;
  assert.throws(()=>validateGlobalDossier(wrong,known,institutions),/inflate/);
});
test('Downloaded materials require valid local path, explicit provenance and matching hash',()=>{
  const ids=new Set(ds.map(d=>d.id)),record=data.sourceArchives.find(r=>ids.has(r.dossierId)&&r.files.length);
  assert.ok(record);
  const wrong=structuredClone(record);wrong.files[0].sha256='0'.repeat(64);
  assert.throws(()=>validateSourceArchive(wrong,ids),/hash mismatch/);
  const unsafe=structuredClone(record);unsafe.files[0].path='sources/global-frontier/'+unsafe.dossierId+'/../../secret';
  assert.throws(()=>validateSourceArchive(unsafe,ids),/Unsafe/);
  const unknown=structuredClone(record);unknown.files[0].license='';
  assert.throws(()=>validateSourceArchive(unknown,ids),/license/);
});
test('New topic selections do not claim an unexecuted original reproduction',()=>{
  assert.ok(ds.every(d=>!d.primaryDisciplineId&&!d.batchId&&d.originalReproductionIds.length===0));
  for(const d of ds){const a=data.sourceArchives.find(a=>a.dossierId===d.id);assert.ok(a);assert.ok(fs.existsSync(new URL('../sources/global-frontier/'+d.id+'/manifest.json',import.meta.url)));}
});

const editions={
  G10:[
    ...Array(5).fill('ip-paris'),...Array(5).fill('ni2026-083'),...Array(5).fill('ni2026-105'),
    ...Array(6).fill('ni2026-021'),...Array(6).fill('ni2026-025'),
    ...Array(7).fill('ni2026-016'),...Array(7).fill('ni2026-094'),
    ...Array(5).fill('ni2026-008'),...Array(5).fill('ni2026-006'),'ni2026-022','ni2026-027'
  ],
  G09:[
    ...Array(6).fill('ni2026-021'),...Array(6).fill('ni2026-025'),
    ...Array(5).fill('ip-paris'),...Array(5).fill('ni2026-083'),...Array(5).fill('ni2026-105'),
    ...Array(6).fill('ni2026-016'),...Array(6).fill('ni2026-094'),
    ...Array(5).fill('ni2026-008'),...Array(5).fill('ni2026-006'),
    'ni2026-029','ni2026-027','ni2026-065','ni2026-199','ni2026-045','ni2026-008'
  ],
  G08:['ni2026-119','ni2026-232','ni2026-410','ni2026-019'],
  G07:['ni2026-161','ni2026-063','ni2026-146','ni2026-029','ni2026-022','ni2026-074','ni2026-038'],
  G06:['ni2026-415','ni2026-056','ni2026-266','ni2026-087','ni2026-168','ni2026-347','ni2026-042'],
  G05:['ni2026-413','ni2026-205','ni2026-106','ni2026-411','ni2026-331','ni2026-119','ni2026-232','ni2026-103','ni2026-231'],
  G02:['ni2026-021','ni2026-025','ni2026-093','ip-paris','ni2026-083','ni2026-105','ni2026-278','ni2026-016','ni2026-094','ni2026-008','ni2026-006','ni2026-238'],
  G03:['ni2026-021','ni2026-025','ni2026-335','ip-paris','ni2026-083','ni2026-105','ni2026-278','ni2026-016','ni2026-094','ni2026-008','ni2026-006','ni2026-097','ni2026-226'],
  G04:['ni2026-021','ni2026-025','ni2026-045','ip-paris','ni2026-083','ni2026-105','ni2026-022','ni2026-016','ni2026-094','ni2026-008','ni2026-006','ni2026-349','ni2026-005','ni2026-009']
};
for(const [id,expected] of Object.entries(editions))test(id+' covers the named institutions with new lead papers',()=>{
  const next=data.researchDossiers.filter(d=>d.collectionId===id);
  assert.deepEqual(next.map(d=>d.institutionKey),expected);
  assert.deepEqual(next.map(d=>d.id),expected.map((_,i)=>id+'-'+String(i+1).padStart(3,'0')));
  const paperKey=d=>{
    const paper=d.sources.find(s=>['paper','preprint'].includes(s.type));
    return (paper.doi||paper.url).toLowerCase().replace(/^https?:\/\/doi\.org\//,'');
  };
  const prior=new Set(data.researchDossiers.filter(d=>d.collectionId!==id).map(paperKey));
  assert.equal(new Set(next.map(paperKey)).size,next.length);
  for(const d of next){
    assert.ok(!prior.has(paperKey(d)),d.id+' duplicates an existing lead paper');
    assert.equal(new Set(d.sources.map(s=>s.url)).size,d.sources.length);
    const archive=data.sourceArchives.find(a=>a.dossierId===d.id);
    assert.ok(archive);
    if(archive.exercise){
      assert.equal(d.reproduction.executionKind,'published-summary-check');
      assert.deepEqual(d.reproduction.tableCheck,archive.exercise);
    }
  }
});

test('Published residual plot is present, attributed and matches its checksum',()=>{
  const record=data.sourceArchives.find(a=>a.dossierId==='G04-014');
  const {figure}=record.exercise;
  assert.ok(figure.alt && figure.caption);
  const d=data.researchDossiers.find(d=>d.id===record.dossierId);
  assert.deepEqual(d.reproduction.tableCheck.figure,figure);
  const stale=structuredClone(record);
  stale.exercise.figure.sha256='0'.repeat(64);
  assert.throws(()=>validateSourceArchive(stale,new Set([record.dossierId])),/figure hash mismatch/);
});

test('G10 comparative readings and independent glacier refit remain accessible',()=>{
  const edition=data.globalCollections.find(c=>c.id==='G10');
  assert.ok(edition.seminars.length>=7);
  const rows=data.researchDossiers.filter(d=>d.collectionId==='G10');
  const linked=new Set(edition.seminars.flatMap(s=>s.ids));
  assert.ok(rows.filter(d=>linked.has(d.id)).every(d=>d.knowledgeCard));
  const glacier=data.sourceArchives.find(a=>a.dossierId==='G10-052');
  assert.ok(glacier.files.some(f=>f.path.endsWith('/refit.R')));
  assert.match(rows.find(d=>d.id===glacier.dossierId).reproduction.scope,/glacier\.vel\.count/);
});
