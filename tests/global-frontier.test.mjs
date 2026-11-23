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
  const ids=new Set(ds.map(d=>d.id)),record=data.sourceArchives.find(r=>r.files.length);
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
