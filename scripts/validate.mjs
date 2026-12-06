import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {loadResearch} from './validate-research.mjs';
import {attachLectures} from './lectures.mjs';
const require=createRequire(import.meta.url);
const C=require('../assets/core.js');
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=name=>JSON.parse(fs.readFileSync(path.join(root,'data',name+'.json'),'utf8'));
const fail=message=>{throw new Error(message);};
export function validate() {
  const disciplines=read('disciplines'), institutions=read('institutions'), resources=read('resources'), rankingSources=read('ranking-sources');
  for(const [name,rows] of Object.entries({disciplines,institutions,resources})){
    if(!Array.isArray(rows))fail(name+' must be an array');
    if(new Set(rows.map(r=>r.id)).size!==rows.length)fail(name+' contains duplicate IDs');
  }
  if(disciplines.length!==40)fail('Expected 40 disciplines');
  if(institutions.length!==500)fail('Expected 500 institutions');
  if(resources.length<40)fail('Expected at least 40 resources');
  const counts={'數學':8,'物理':8,'化學':6,'地球與行星':6,'生命科學':6,'交叉理學':6};
  for(const [group,count] of Object.entries(counts))if(disciplines.filter(d=>d.group===group).length!==count)fail('Group count mismatch: '+group);
  for(const d of disciplines){
    for(const key of ['id','slug','name','nameEn','group','tagline','description'])if(typeof d[key]!=='string'||!d[key])fail(d.id+' missing '+key);
    if(d.topics.length!==5||d.learningPath.length!==3||!d.prerequisites.length||!d.resourceIds.length)fail(d.id+' incomplete learning plan');
    if(!['title','question','method','deliverable'].every(k=>d.practice[k]))fail(d.id+' incomplete practice');
    for(const id of d.relatedDisciplineIds)if(!disciplines.some(x=>x.id===id)||id===d.id)fail(d.id+' invalid related ID '+id);
    for(const id of d.resourceIds)if(!resources.some(r=>r.id===id&&r.disciplineIds.includes(d.id)))fail(d.id+' missing reciprocal resource '+id);
  }
  for(const r of resources){if(!C.safeUrl(r.url)||!r.title||!r.institution||!r.checkedOn||!r.verificationStatus)fail(r.id+' incomplete provenance');for(const id of r.disciplineIds)if(!disciplines.some(d=>d.id===id))fail(r.id+' unknown discipline');}
  institutions.forEach((i,n)=>{if(i.rank!==n+1||i.rankingYear!==2026||!i.name||!i.country||!C.safeUrl(i.rankingSourceUrl))fail('Invalid institution '+i.id);if(i.researchStatus!=='待挖掘')fail('Review research status before changing publication counts');});
  if(!rankingSources.sources?.length)fail('Missing ranking source');
  for(const d of disciplines)if(C.lineDraft(d,resources).length>4500)fail('LINE draft too long: '+d.id);
  const template=read('research-template');
  if(template.isTemplate!==true)fail('Research template must be marked as a template');
  const research=loadResearch(disciplines,institutions);
  attachLectures(root,research.researchDossiers);
  return {schemaVersion:5,version:'4.11.0',updatedAt:'2026-12-06',title:'愛因斯坦理科實踐學院',lineAccount:'@530pgchc',disciplines,institutions,resources,rankingSources,...research};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const data=validate();
  console.log(`Validated ${data.researchDossiers.length} research dossiers, ${data.researchTracks.length} doctoral tracks, ${data.institutions.length} institutions; citations, evidence levels and reproduction protocols are consistent.`);
}
