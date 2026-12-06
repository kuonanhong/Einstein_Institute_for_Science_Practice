(function(root){
  'use strict';
  function literature(dossiers){
    const map=new Map();
    for(const d of dossiers)for(const s of d.sources){
      const key=s.doi?`doi:${s.doi.toLowerCase().replace(/^https?:\/\/doi\.org\//,'')}`:s.url.replace(/\/$/,'');
      if(!map.has(key))map.set(key,{...s,dossierIds:[],variants:[]});
      const record=map.get(key);
      if(!record.dossierIds.includes(d.id))record.dossierIds.push(d.id);
      let variant=record.variants.find(v=>v.url===s.url&&v.year===s.year&&v.status===s.status&&v.verificationScope===s.verificationScope);
      if(!variant){variant={title:s.title,url:s.url,year:s.year,status:s.status,verificationScope:s.verificationScope,dossierIds:[]};record.variants.push(variant);}
      if(!variant.dossierIds.includes(d.id))variant.dossierIds.push(d.id);
    }
    return [...map.values()];
  }
  function sourceYears(d){return d.sources.filter(s=>['paper','preprint'].includes(s.type)).map(s=>s.year).filter(Number.isInteger);}
  function originalRuns(d,original){return original?.records?.filter(r=>d.originalReproductionIds?.includes(r.id)||d.sources.some(s=>s.doi&&s.doi.toLowerCase()===r.paper.doi?.toLowerCase()))||[];}
  function originalMarkdown(records){return records.length?'## 部分原始結果重現\n\n'+records.map(r=>`### ${r.title}\n\n原始論文：${r.paper.title} (${r.paper.url})\n驗收位置：${r.target.locator}\n狀態：${r.status}\n方法：${r.method}\n範圍：${r.scope}\n\n\`\`\`json\n${JSON.stringify({target:r.target,observed:r.observed,checks:r.checks,unresolvedComparisons:r.unresolvedComparisons||[]},null,2)}\n\`\`\`\n\n程式來源（${r.sourceCode.role||'見方法說明'}）：${r.sourceCode.url}\n固定版本：${r.sourceCode.revision}\n授權：${r.sourceCode.license}\n${r.sourceCode.note||''}\n\n本機執行程式：\n${(r.localCode||[]).map(s=>`- ${s.path}：${s.sha256}`).join('\n')}\n\n${r.dataSources.map(s=>`- 資料：${s.url}\n  檔案：${s.path}\n  SHA-256：${s.sha256}`).join('\n')}\n\n重跑：\n\`\`\`sh\n${r.commands.join('\n')}\n\`\`\`\n\n執行：${r.executedAt}\n\n實際環境：\n\`\`\`json\n${JSON.stringify(r.environment,null,2)}\n\`\`\`\n\n限制：${r.limitations}\n產物：${r.artifacts.join(', ')}`).join('\n\n')+'\n\n':'';}
  function lineDraft(d,report,original){
    const run=report?.records?.find(r=>r.disciplineId===d.primaryDisciplineId);
    const s=d.sources.find(s=>['paper','preprint'].includes(s.type))||d.sources[0];
    return `【愛因斯坦理科實踐學院｜博士研究導讀】\n${d.title}\n\n研究問題：${d.researchQuestion}\n\n方法：${d.methods.slice(0,2).join('；')}\n\n已報告結果：${d.results[0].claim}\n\n適用限制：${d.results[0].limits}\n\n原始來源：${s.title}（${s.year}；${s.status}）\n${s.url}\n\n機構關係：${d.institutionRelation}\n查核日：${d.checkedOn}。${originalRuns(d,original).some(r=>r.status==='partial-original-result-reproduced')?'本篇另有部分原始結果重現紀錄；限於指定圖表或數值，原論文完整重現尚未完成。':originalRuns(d,original).length?'已實際執行原始結果比對，尚未重現指定原文目標；差異及版本限制已記錄。':run?.status==='passed'?'本學院縮小模型基準已執行；原論文完整重現尚未完成。':d.reproduction.tableCheck?'已執行數值核對。'+d.reproduction.tableCheck.summary:'這是研究導讀，重現任務尚未執行。'}\n郭南宏（官方帳號） @530pgchc`;
  }
  const site='https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/';
  function lectureTime(seconds){
    const s=Math.floor(seconds);
    return Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
  }
  function lectureMarkdown(d){
    const v=d.lecture;
    if(!v)return '';
    return ['## 影音導讀','',
      '[分章播放]('+site+'#/cards/'+d.id+') · [影片 MP4](<'+new URL(v.url,site).href+'>) · [繁中逐字稿]('+site+v.transcript+') · [字幕 VTT]('+site+v.captions+')','',
      ...v.chapters.map(c=>'- '+lectureTime(c.start)+' '+c.title),'',''].join('\n');
  }
  function markdown(d,report,original){
    const run=report?.records?.find(r=>r.disciplineId===d.primaryDisciplineId);
    const cite=ids=>ids.map(id=>{const i=d.sources.findIndex(s=>s.id===id);return i>=0?`[${i+1}](<${d.sources[i].url}>)`:'';}).join(' ');
    const list=xs=>xs.map(x=>'- '+x).join('\n');
    return `# ${d.title}\n\n${d.titleEn}\n\n學門：${d.primaryDisciplineId||d.disciplineIds.join(', ')}\n機構：${d.institutionName}\n關係：${d.institutionRelation}\n${d.institutionLinks?d.institutionLinks.map(l=>`機構 ${l.id}：${l.relation} ${cite(l.sourceIds)}`).join('\n'):''}\n狀態：${d.status}\n查核：${d.checkedOn}\n\n${lectureMarkdown(d)}## 研究問題\n\n${d.researchQuestion}\n\n${d.summary}\n\n## 前沿意義\n\n${d.whyFrontier}\n\n## 先備理論\n\n${list(d.prerequisites)}\n\n## 形式系統\n\n\`\`\`text\n${d.formalism.equation}\n\`\`\`\n\n${list(d.formalism.notation)}\n\n假設：\n${list(d.formalism.assumptions)}\n\n${d.formalism.interpretation}\n\n${d.derivation?`## 核心理論推導\n\n${d.derivation.map((s,i)=>`### ${i+1}. ${s.title}\n\n\`\`\`text\n${s.equation}\n\`\`\`\n\n${s.reason} ${cite(s.sourceIds)}\n\n成立條件：${Array.isArray(s.assumptions)?s.assumptions.join('；'):s.assumptions}`).join('\n\n')}\n\n`:''}## 證據與結果\n\n${d.results.map(r=>`${r.claim} ${cite(r.sourceIds)}\n\n證據閱讀範圍：${r.evidenceLevel}\n限制：${r.limits}`).join('\n\n')}\n\n## 方法\n\n${list(d.methods)}\n\n## 未解問題\n\n${d.openQuestions.map(q=>`- ${q.question}（${q.kind==='author-stated'?'來源提出':'編輯延伸提案'}）${cite(q.sourceIds)}`).join('\n')}\n\n## 重現研究設計：${d.reproduction.title}\n\n輸入：${d.reproduction.inputs}\n\n${d.reproduction.steps.map((s,i)=>`${i+1}. ${s}`).join('\n')}\n\n基線：${d.reproduction.baseline}\n\n診斷：\n${list(d.reproduction.diagnostics)}\n\n交付：\n${list(d.reproduction.deliverables)}\n\n計算資源：${d.reproduction.compute}\n範圍：${d.reproduction.scope}\n預期用途：${d.reproduction.expectedOutcome}\n\n${d.reproduction.artifact?`## 可執行縮小模型\n\n程式：${d.reproduction.artifact}\n執行：\`python3 practices/run_all.py --discipline ${d.primaryDisciplineId}\`\n\n${run?`狀態：${run.status}；執行時間：${report.executedAt}；Python ${report.environment.python}\n固定種子：${run.seed}；相同輸入兩次一致：${run.repeatIdentical}\nSHA-256：${run.sha256}\n\n限制：${run.limitations}\n\n\`\`\`json\n${JSON.stringify({parameters:run.parameters,metrics:run.metrics,checks:run.checks},null,2)}\n\`\`\`\n`:'實際執行紀錄請見 reports/practice-results.json。'}\n原始論文的完整實驗／證明未因此視為已重現。\n\n`:''}${originalMarkdown(originalRuns(d,original))}${d.reproduction.tableCheck?`## 已執行的數值核對\n\n${d.reproduction.tableCheck.summary}\n\n[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/${d.reproduction.tableCheck.script.path})${d.reproduction.tableCheck.figure?`\n\n![${d.reproduction.tableCheck.figure.alt}](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/${d.reproduction.tableCheck.figure.path})\n\n${d.reproduction.tableCheck.figure.caption}`:''}\n\n`:''}${d.collectionId?`## 本機來源材料\n\n材料清單：sources/global-frontier/${d.id}/manifest.json\n包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。\n\n`:''}## 閱讀次序\n\n${d.readingPath.map(p=>`- ${cite([p.sourceId])} ${p.purpose}`).join('\n')}\n\n${d.relatedStudies?.length?`## 跨學門比較閱讀\n\n${d.relatedStudies.map(r=>`- ${r.title}（${r.id}）：${r.reason}`).join('\n')}\n\n`:''}## 參考文獻\n\n${d.sources.map((s,i)=>`[${i+1}] ${s.authors.join(', ')}. ${s.title}. ${s.year??'頁面未標年份'}. ${s.status}. ${s.url}\nDOI: ${s.doi||'未提供'}\n查核範圍：${s.verificationScope}`).join('\n\n')}\n`;
  }
  function cardFilename(d){return 'einstein-research-'+d.id.toLowerCase()+'.md';}
  function knowledgeCardMarkdown(d){
    const card=d.knowledgeCard;
    const refs=d.lecture?d.sources:card.sourceIds.map(id=>d.sources.find(s=>s.id===id));
    const paper=d.sources.find(s=>s.type==='paper'||s.type==='preprint');
    return [
      '# '+card.question,
      '類別: 參考資料',
      '來源: '+paper.url,
      '網頁版: '+site+'#/cards/'+d.id,
      '原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/'+d.reproduction.tableCheck.script.path,
      '關鍵字: '+[d.id,d.institutionName,...d.tags].join('、'),
      '消化日期: '+d.checkedOn,
      '消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值',
      '權限: 公開','',
      '## 一句話回答','',card.answer,'',
      ...(d.lecture?[lectureMarkdown(d).trimEnd(),'']:[]),
      '## 研究與證據','',d.institutionRelation,'',d.results[0].claim,'',
      '## 小郭逐步推理','',...card.reasoning.map((step,i)=>(i+1)+'. '+step+'\n'),
      ...(d.lecture?['## 公式與成立條件','',...d.derivation.map((s,i)=>
        (i+1)+'. '+s.title+'\n\n   '+s.equation+'\n\n   '+s.reason+'\n\n   條件　'+[].concat(s.assumptions).join('、')+'\n'),
        '## 未解與延伸問題','',...d.openQuestions.map(q=>'- '+q.question+'（'+(q.kind==='author-stated'?'作者提出':'編者延伸')+'）'),'',
        '## 重算範圍','',d.reproduction.scope,'',...d.results.slice(1).map(r=>r.claim+' '+r.limits+'\n')]:[]),
      '## 可以推到哪裡','',card.boundary,'',
      '## 自己算一次','',card.recallQuestion,'',card.recallAnswer,'',
      '## 數值核對','',d.reproduction.tableCheck.summary,'',site+d.reproduction.tableCheck.script.path,'',
      '## 來源與查閱範圍','',...refs.map(s=>s.authors.join(', ')+'. '+s.title+(s.year||!d.lecture?' ('+s.year+')':'')+'。'+s.status+'。'+s.verificationScope+'\n'+s.url+'\n'),
      '完整推導與未解問題 '+site+'#/frontier/'+d.id,''
    ].join('\n');
  }
  root.ResearchCore={literature,sourceYears,lineDraft,markdown,originalRuns,originalMarkdown,cardFilename,knowledgeCardMarkdown,lectureTime};
  if(typeof module!=='undefined'&&module.exports)module.exports=root.ResearchCore;
})(globalThis);
