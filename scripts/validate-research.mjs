import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const files=['frontier-ias','frontier-mit','frontier-harvard-sinica'];
const completeFiles=['complete-math-physics','complete-materials-earth','complete-life-computation'];
const assert=(condition,message)=>{if(!condition)throw new Error(message);};
const nonempty=v=>typeof v==='string'&&v.trim().length>0;
const strings=(v,min=1)=>Array.isArray(v)&&v.length>=min&&v.every(nonempty);
export function validateDossier(d,disciplineIds){
  const p=d.id||'Unknown dossier';
  for(const key of ['id','title','titleEn','institutionKey','institutionName','institutionRelation','summary','researchQuestion','whyFrontier','checkedOn','status'])assert(nonempty(d[key]),`${p}: missing ${key}`);
  assert(['ias','mit','harvard','sinica','ip-paris'].includes(d.institutionKey)||/^ni2026-\d{3}$/.test(d.institutionKey),p+': unknown institution');
  assert(strings(d.disciplineIds)&&d.disciplineIds.every(id=>disciplineIds.has(id)),p+': invalid discipline reference');
  assert(strings(d.prerequisites,3)&&strings(d.methods,3),p+': insufficient research methods');
  assert(d.formalism&&nonempty(d.formalism.equation)&&nonempty(d.formalism.interpretation)&&strings(d.formalism.notation)&&strings(d.formalism.assumptions),p+': incomplete formalism');
  assert(Array.isArray(d.sources)&&d.sources.length>=3,p+': at least three sources required');
  const sourceIds=new Set(d.sources.map(s=>s.id));
  assert(sourceIds.size===d.sources.length,p+': duplicate source IDs');
  assert(d.sources.some(s=>['paper','preprint'].includes(s.type))&&d.sources.some(s=>s.type==='institution'),p+': paper and institutional provenance required');
  for(const s of d.sources){
    assert(['id','title','url','status','verifiedOn','verificationScope'].every(k=>nonempty(s[k])),p+': incomplete source');
    assert(Array.isArray(s.authors)&&s.authors.every(nonempty),p+': invalid authors');
    assert(/^https?:\/\//.test(s.url),p+': unsupported source URL');
    assert(s.year===null||Number.isInteger(s.year)&&s.year>=1900&&s.year<=2026,p+': invalid publication year');
    if(['paper','preprint'].includes(s.type))assert(Number.isInteger(s.year),p+': paper year required');
  }
  assert(Array.isArray(d.results)&&d.results.length>=2,p+': evidence required');
  for(const r of d.results){assert(nonempty(r.claim)&&nonempty(r.limits),p+': result needs claim and limits');assert(['full-text','abstract','institution-summary'].includes(r.evidenceLevel),p+': invalid evidence level');assert(strings(r.sourceIds)&&r.sourceIds.every(id=>sourceIds.has(id)),p+': result cites missing source');}
  assert(Array.isArray(d.openQuestions)&&d.openQuestions.length>=2,p+': open questions required');
  for(const q of d.openQuestions){assert(nonempty(q.question)&&['author-stated','editorial-proposal'].includes(q.kind),p+': invalid question classification');assert(Array.isArray(q.sourceIds)&&q.sourceIds.every(id=>sourceIds.has(id)),p+': question cites missing source');if(q.kind==='author-stated')assert(q.sourceIds.length>0,p+': author-stated question needs source');}
  const r=d.reproduction;
  assert(r&&['title','inputs','baseline','compute','scope','expectedOutcome'].every(k=>nonempty(r[k]))&&strings(r.steps,4)&&strings(r.diagnostics,2)&&strings(r.deliverables,2),p+': incomplete reproduction protocol');
  assert(Array.isArray(d.readingPath)&&d.readingPath.length>=2&&d.readingPath.every(p=>sourceIds.has(p.sourceId)&&nonempty(p.purpose)),p+': invalid reading path');
  return d;
}
export function validatePrimaryDossier(d,disciplineIds,institutionIds){
  validateDossier(d,disciplineIds);
  const p=d.id, sources=new Set(d.sources.map(s=>s.id));
  assert(disciplineIds.has(d.primaryDisciplineId)&&d.disciplineIds.includes(d.primaryDisciplineId),p+': invalid primary discipline');
  assert(d.id==='D-'+d.primaryDisciplineId,p+': ID must identify primary discipline');
  assert(strings(d.institutionIds)&&d.institutionIds.every(id=>institutionIds.has(id)),p+': unknown ranked institution');
  if(d.institutionKey.startsWith('ni2026-'))assert(d.institutionIds.includes(d.institutionKey),p+': primary institution must have affiliation evidence');
  for(const s of d.sources)if(['paper','preprint'].includes(s.type))assert(!/\.{3}|…/.test(s.title),p+': paper title must not be abbreviated');
  assert(Array.isArray(d.institutionLinks)&&d.institutionLinks.length===new Set(d.institutionIds).size,p+': affiliation links required');
  assert(new Set(d.institutionLinks.map(l=>l.id)).size===d.institutionLinks.length,p+': duplicate affiliation');
  for(const l of d.institutionLinks)assert(d.institutionIds.includes(l.id)&&nonempty(l.relation)&&strings(l.sourceIds)&&l.sourceIds.every(id=>sources.has(id)),p+': affiliation must cite existing evidence');
  assert(Array.isArray(d.derivation)&&d.derivation.length>=4,p+': at least four derivation steps required');
  for(const s of d.derivation)assert(nonempty(s.title)&&nonempty(s.equation)&&nonempty(s.reason)&&(nonempty(s.assumptions)||strings(s.assumptions))&&strings(s.sourceIds)&&s.sourceIds.every(id=>sources.has(id)),p+': incomplete or unreferenced derivation step');
  assert(d.reproduction.executionKind==='reduced-model-benchmark',p+': execution scope required');
  assert(d.reproduction.artifact===`practices/modules/${d.primaryDisciplineId}.py`,p+': invalid artifact path');
  assert(fs.existsSync(path.join(root,d.reproduction.artifact)),p+': practice artifact missing');
  return d;
}
export function validatePracticeReport(report,primaryDossiers){
  assert(report.total===40&&report.passed===40&&Array.isArray(report.records)&&report.records.length===40,'Need 40 actually executed passing benchmarks');
  assert(new Set(report.records.map(r=>r.disciplineId)).size===40,'Duplicate benchmark record');
  const hash=p=>createHash('sha256').update(fs.readFileSync(path.join(root,p))).digest('hex');
  assert(report.runnerSha256===hash('practices/run_all.py'),'Runner changed: rerun benchmarks');
  for(const d of primaryDossiers){
    const r=report.records.find(r=>r.disciplineId===d.primaryDisciplineId);
    assert(r&&r.status==='passed'&&r.repeatIdentical===true&&r.executionKind==='reduced-model-benchmark',d.id+': no passing repeatable benchmark');
    assert(r.artifact===d.reproduction.artifact&&r.sha256===hash(r.artifact),d.id+': stale benchmark source hash');
    assert(r.checks&&Object.keys(r.checks).length>=2&&Object.values(r.checks).every(v=>v===true),d.id+': benchmark checks failed');
    assert(r.metrics&&Object.keys(r.metrics).length&&nonempty(r.limitations),d.id+': missing benchmark evidence');
  }
  return report;
}
export function validateBatchProfile(p,dossiers,institutions){
  const i=institutions.find(i=>i.id===p.institutionId);
  assert(i&&i.rank<=25&&p.batchId==='B01','B01 profile must refer to ranks 1–25');
  assert(p.status==='scoped-profile-complete'&&['reviewedOn','officialUrl','scope','selectionRationale','limitations'].every(k=>nonempty(p[k])),'Incomplete scoped institution profile');
  assert(/^https?:\/\//.test(p.officialUrl)&&strings(p.nextQuestions,2),'Profile needs official source and next questions');
  assert(Array.isArray(p.units)&&p.units.length>=2&&p.units.every(u=>nonempty(u.name)&&/^https?:\/\//.test(u.url)&&nonempty(u.researchFocus)),'Profile needs two sourced research units');
  assert(strings(p.dossierIds)&&p.dossierIds.every(id=>dossiers.some(d=>d.id===id&&d.institutionKey===p.institutionId&&d.batchId==='B01')),'Profile must cite its own institution dossier');
  return p;
}
export function validateBatchDossier(d,disciplineIds,institutionIds){
  validateDossier(d,disciplineIds);
  const sources=new Set(d.sources.map(s=>s.id));
  assert(!d.primaryDisciplineId&&d.batchId==='B01'&&d.id==='B01-'+d.institutionKey.slice(-3),'Invalid batch dossier identity');
  assert(disciplineIds.has(d.focusDisciplineId)&&d.disciplineIds.includes(d.focusDisciplineId),'Invalid batch focus discipline');
  assert(nonempty(d.group)&&strings(d.tags),'Batch display metadata required');
  assert(strings(d.institutionIds)&&d.institutionIds.includes(d.institutionKey)&&d.institutionIds.every(id=>institutionIds.has(id)),'Batch dossier needs ranked affiliation');
  assert(Array.isArray(d.institutionLinks)&&new Set(d.institutionLinks.map(l=>l.id)).size===d.institutionIds.length,'Batch affiliation links required');
  for(const l of d.institutionLinks)assert(d.institutionIds.includes(l.id)&&nonempty(l.relation)&&strings(l.sourceIds)&&l.sourceIds.every(id=>sources.has(id)),'Batch affiliation lacks source');
  assert(Array.isArray(d.derivation)&&d.derivation.length>=4,'Batch dossier needs four derivation steps');
  for(const s of d.derivation)assert(nonempty(s.title)&&nonempty(s.equation)&&nonempty(s.reason)&&(nonempty(s.assumptions)||strings(s.assumptions))&&strings(s.sourceIds)&&s.sourceIds.every(id=>sources.has(id)),'Incomplete batch derivation');
  return d;
}
export function validateOriginalReport(report,institutionIds){
  assert(Array.isArray(report.records)&&report.records.length>=2,'Need original-result reproduction records');
  assert(new Set(report.records.map(r=>r.id)).size===report.records.length,'Duplicate original reproduction ID');
  const local=p=>{assert(nonempty(p)&&!path.isAbsolute(p)&&!p.split('/').includes('..'),'Unsafe reproduction path');return path.join(root,p);};
  for(const r of report.records){
    assert(['id','title','method','scope','limitations','status','executedAt'].every(k=>nonempty(r[k])),'Incomplete original reproduction report');
    assert(r.paper&&nonempty(r.paper.title)&&/^https?:\/\//.test(r.paper.url),'Original paper required');
    assert(strings(r.institutionIds)&&r.institutionIds.every(id=>institutionIds.has(id)),'Reproduction institution unknown');
    assert(r.sourceCode&&nonempty(r.sourceCode.url)&&nonempty(r.sourceCode.revision)&&nonempty(r.sourceCode.license),'Pinned author code required');
    assert(r.target&&nonempty(r.target.locator)&&nonempty(r.target.description)&&nonempty(r.target.toleranceReason)&&r.target.expected!==undefined&&r.target.tolerance!==undefined,'Original comparison target required');
    assert(strings(r.commands)&&r.environment&&Array.isArray(r.dataSources)&&r.dataSources.length,'Reproduction inputs and commands required');
    for(const s of r.dataSources){assert(/^https?:\/\//.test(s.url),'Data source URL required');assert(createHash('sha256').update(fs.readFileSync(local(s.path))).digest('hex')===s.sha256,'Stale original data hash: '+s.path);}
    assert(Array.isArray(r.localCode)&&r.localCode.length,'Executed local code hashes required');
    for(const s of r.localCode)assert(createHash('sha256').update(fs.readFileSync(local(s.path))).digest('hex')===s.sha256,'Stale original code hash: '+s.path);
    assert(strings(r.artifacts)&&r.artifacts.every(p=>fs.existsSync(local(p))),'Missing reproduction artifact');
    if(r.status==='partial-original-result-reproduced')assert(r.observed!==undefined&&r.checks&&Object.keys(r.checks).length>0&&Object.values(r.checks).every(v=>v===true),'Original result cannot pass with failed checks');
  }
  return report;
}
export function validateGlobalDossier(d,disciplineIds,institutionIds){
  validateDossier(d,disciplineIds);
  const sources=new Set(d.sources.map(s=>s.id));
  assert(/^G\d{2}$/.test(d.collectionId)&&/^G\d{2}-\d{3}$/.test(d.id)&&d.id.startsWith(d.collectionId+'-')&&!d.batchId&&!d.primaryDisciplineId,'Global selection must not inflate ranked batch or primary discipline coverage');
  assert(disciplineIds.has(d.focusDisciplineId)&&d.disciplineIds.includes(d.focusDisciplineId)&&nonempty(d.group)&&strings(d.tags),'Invalid global focus metadata');
  assert(Array.isArray(d.institutionIds)&&d.institutionIds.every(id=>institutionIds.has(id)),'Unknown global ranked affiliation');
  assert(d.institutionKey==='ip-paris'||d.institutionIds.includes(d.institutionKey),'Missing global primary affiliation');
  assert(Array.isArray(d.institutionLinks)&&new Set(d.institutionLinks.map(l=>l.id)).size===d.institutionIds.length,'Global affiliation links required');
  for(const l of d.institutionLinks)assert(d.institutionIds.includes(l.id)&&nonempty(l.relation)&&strings(l.sourceIds)&&l.sourceIds.every(id=>sources.has(id)),'Global affiliation lacks evidence');
  assert(d.sources.length>=4&&Array.isArray(d.derivation)&&d.derivation.length>=5,'Global research requires four sources and five derivation steps');
  for(const s of d.derivation)assert(nonempty(s.title)&&nonempty(s.equation)&&nonempty(s.reason)&&(nonempty(s.assumptions)||strings(s.assumptions))&&strings(s.sourceIds)&&s.sourceIds.every(id=>sources.has(id)),'Incomplete global derivation');
  if(d.knowledgeCard||['G05','G06','G07','G08','G09','G10'].includes(d.collectionId)){
    const k=d.knowledgeCard;
    assert(k&&['question','answer','boundary','recallQuestion','recallAnswer'].every(key=>nonempty(k[key])),'Incomplete knowledge card '+d.id);
    assert(strings(k.reasoning)&&k.reasoning.length>=3,'Knowledge card reasoning missing '+d.id);
    assert(strings(k.sourceIds)&&new Set(k.sourceIds).size===k.sourceIds.length&&k.sourceIds.every(id=>sources.has(id))&&
      d.sources.some(s=>k.sourceIds.includes(s.id)&&['paper','preprint'].includes(s.type)),'Invalid knowledge card evidence '+d.id);
  }
  return d;
}
export function validateSourceArchive(record,dossierIds){
  assert(dossierIds.has(record.dossierId)&&Array.isArray(record.files),'Unknown archive dossier');
  for(const f of record.files){
    assert(nonempty(f.path)&&f.path.startsWith('sources/global-frontier/'+record.dossierId+'/')&&!f.path.split('/').includes('..')&&!path.isAbsolute(f.path),'Unsafe source archive path');
    assert(/^https?:\/\//.test(f.url)&&nonempty(f.license)&&nonempty(f.description),'Archive provenance and license required');
    assert(createHash('sha256').update(fs.readFileSync(path.join(root,f.path))).digest('hex')===f.sha256,'Source archive hash mismatch: '+f.path);
  }
  if(record.exercise){
    const {script,summary,figure}=record.exercise;
    const base='sources/global-frontier/'+record.dossierId+'/';
    assert(nonempty(summary)&&script?.path.startsWith(base)&&/^[\w-]+\.py$/.test(script.path.slice(base.length)),'Invalid table-check script');
    assert(createHash('sha256').update(fs.readFileSync(path.join(root,script.path))).digest('hex')===script.sha256,'Table-check script hash mismatch: '+script.path);
    if(figure){
      assert(figure.path?.startsWith(base)&&/^[\w-]+\.png$/.test(figure.path.slice(base.length))&&nonempty(figure.alt)&&nonempty(figure.caption),'Invalid check figure');
      assert(createHash('sha256').update(fs.readFileSync(path.join(root,figure.path))).digest('hex')===figure.sha256,'Check figure hash mismatch: '+figure.path);
    }
  }
  return record;
}
export function createInstitutionLedger(institutions,dossiers,profiles=[]){
  return institutions.map(i=>{
    const linked=dossiers.filter(d=>(d.institutionLinks||[]).some(l=>l.id===i.id));
    const profile=profiles.find(p=>p.institutionId===i.id);
    return {id:i.id,rank:i.rank,name:i.name,country:i.country,batch:'B'+String(Math.ceil(i.rank/25)).padStart(2,'0'),
      status:profile?'scoped-profile-complete':linked.length?'topic-evidence-linked':'queued',
      statusLabel:profile?'已完成首輪研究群與代表論文盤點':linked.length?'已有專題證據連結':'待盤點',
      scopedProfileComplete:!!profile,
      fullInstitutionReviewComplete:false,
      dossierIds:linked.map(d=>d.id),disciplineIds:[...new Set(linked.map(d=>d.primaryDisciplineId||d.focusDisciplineId).filter(Boolean))],
      evidence:linked.map(d=>{const l=d.institutionLinks.find(l=>l.id===i.id);return {dossierId:d.id,relation:l.relation,sources:l.sourceIds.map(id=>{const s=d.sources.find(s=>s.id===id);return {id:s.id,url:s.url,title:s.title};})};})};
  });
}
export function loadResearch(disciplines,institutions){
  const read=name=>JSON.parse(fs.readFileSync(path.join(root,'data',name+'.json'),'utf8'));
  const supplemental=files.flatMap(read),primary=completeFiles.flatMap(read);
  assert(primary.length===40&&new Set(primary.map(d=>d.primaryDisciplineId)).size===40,'Need one primary dossier per discipline');
  const batchDossiers=['01-13','14-25'].flatMap(n=>read('batch01-dossiers-'+n));
  const institutionProfiles=['01-13','14-25'].flatMap(n=>read('batch01-institutions-'+n));
  assert(batchDossiers.length===25&&new Set(batchDossiers.map(d=>d.institutionKey)).size===25,'Need 25 distinct B01 institution dossiers');
  assert(institutionProfiles.length===25&&new Set(institutionProfiles.map(p=>p.institutionId)).size===25,'Need 25 distinct B01 profiles');
  const collections=read('global-collections');
  const globalCollections=collections.map(({id,label,description,count,seminars})=>({id,label,description,count,...(seminars?{seminars}:{})}));
  assert(new Set(collections.map(c=>c.id)).size===collections.length,'Duplicate global collection');
  const globalDossiers=collections.flatMap(c=>{
    const rows=c.regions.flatMap(region=>read(c.filePrefix+region));
    assert(rows.length===c.count&&rows.every(d=>d.collectionId===c.id),'Invalid collection '+c.id);
    for(const s of c.seminars||[]){
      assert(nonempty(s.question)&&nonempty(s.prompt)&&strings(s.ids,2)&&
        new Set(s.ids).size===s.ids.length&&s.ids.every(id=>rows.some(d=>d.id===id)),
        'Invalid comparative reading in '+c.id);
    }
    return rows;
  });
  const globalIds=new Set(globalDossiers.map(d=>d.id));
  const sourceArchives=globalDossiers.map(d=>validateSourceArchive(JSON.parse(fs.readFileSync(path.join(root,'sources/global-frontier',d.id,'manifest.json'),'utf8')),globalIds));
  assert(sourceArchives.every((a,n)=>a.dossierId===globalDossiers[n].id),'Source archive must match its dossier directory');
  for(const [i,archive] of sourceArchives.entries()){
    if(globalDossiers[i].knowledgeCard)assert(archive.exercise,archive.dossierId+': knowledge card requires an executable check');
    if(archive.exercise){
      globalDossiers[i].reproduction.tableCheck=archive.exercise;
      globalDossiers[i].reproduction.executionKind='published-summary-check';
    }
  }
  const additionalInstitutions=read('additional-institutions');
  const researchDossiers=[...primary,...batchDossiers,...globalDossiers,...supplemental];
  assert(new Set(researchDossiers.map(d=>d.id)).size===researchDossiers.length,'Duplicate dossier IDs');
  const known=new Set(disciplines.map(d=>d.id));
  for(const d of researchDossiers)validateDossier(d,known);
  const knownInstitutions=new Set(institutions.map(i=>i.id));
  for(const d of globalDossiers){validateGlobalDossier(d,known,knownInstitutions);assert(d.group===disciplines.find(x=>x.id===d.focusDisciplineId).group,'Global group mismatch');}
  for(const d of batchDossiers){validateBatchDossier(d,known,knownInstitutions);assert(d.group===disciplines.find(x=>x.id===d.focusDisciplineId).group,d.id+': batch discipline group mismatch');}
  for(const p of institutionProfiles)validateBatchProfile(p,batchDossiers,institutions);
  const reportFiles=['reports/original-reproductions.json','reports/ppi-reproduction.json'].filter(p=>fs.existsSync(path.join(root,p)));
  const originalReports=reportFiles.map(p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8')));
  const originalReproductions=validateOriginalReport({schemaVersion:1,reportFiles,executedAt:originalReports.map(r=>r.executedAt).sort().at(-1),records:originalReports.flatMap(r=>r.records)},knownInstitutions);
  const doi=s=>(s||'').toLowerCase().replace(/^https?:\/\/doi\.org\//,'');
  for(const d of researchDossiers)d.originalReproductionIds=originalReproductions.records.filter(r=>d.sources.some(s=>s.doi&&doi(s.doi)===doi(r.paper.doi))).map(r=>r.id);
  for(const d of primary){validatePrimaryDossier(d,known,new Set(institutions.map(i=>i.id)));assert(d.group===disciplines.find(x=>x.id===d.primaryDisciplineId).group,d.id+': primary discipline group mismatch');}
  const researchTracks=JSON.parse(fs.readFileSync(path.join(root,'data/research-tracks.json'),'utf8'));
  assert(researchTracks.length===40&&new Set(researchTracks.map(t=>t.disciplineId)).size===40,'Need 40 unique research tracks');
  for(const t of researchTracks){assert(known.has(t.disciplineId)&&nonempty(t.researchQuestion)&&nonempty(t.criticalBoundary)&&nonempty(t.deliverable)&&strings(t.prerequisites,3)&&strings(t.methods,3),'Incomplete track '+t.id);}
  const practiceResults=validatePracticeReport(JSON.parse(fs.readFileSync(path.join(root,'reports/practice-results.json'),'utf8')),primary);
  const researchConnections=read('research-connections');
  for(const c of researchConnections)assert(c.from!==c.to&&researchDossiers.some(d=>d.id===c.from)&&researchDossiers.some(d=>d.id===c.to)&&nonempty(c.reason),'Invalid cross-discipline research connection');
  for(const d of researchDossiers)d.relatedStudies=researchConnections.filter(c=>c.from===d.id||c.to===d.id).map(c=>{const other=researchDossiers.find(x=>x.id===(c.from===d.id?c.to:c.from));return {id:other.id,title:other.title,reason:c.reason};});
  const institutionLedger=createInstitutionLedger(institutions,[...primary,...batchDossiers,...globalDossiers],institutionProfiles);
  const researchBatches=Array.from({length:20},(_,n)=>{const id='B'+String(n+1).padStart(2,'0'),rows=institutionLedger.filter(i=>i.batch===id);return {id,rankFrom:n*25+1,rankTo:(n+1)*25,total:25,linked:rows.filter(i=>i.dossierIds.length).length,scopedProfiles:rows.filter(i=>i.scopedProfileComplete).length,fullyReviewed:0,institutionIds:rows.map(i=>i.id)};});
  return {globalCollections,researchDossiers,researchTracks,practiceResults,institutionLedger,researchBatches,researchConnections,institutionProfiles,originalReproductions,sourceArchives,additionalInstitutions};
}
