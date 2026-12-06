(function(){
  'use strict';
  const D=window.ACADEMY_DATA,C=window.AcademyCore,e=C.esc;
  const rows=collection=>D.researchDossiers.filter(d=>d.collectionId===collection);
  const material=d=>D.sourceArchives.find(a=>a.dossierId===d.id);
  const localLink=(path,label)=>`<a class="research-link" href="${e(path)}" download>${e(label)}</a>`;
  const time=ResearchCore.lectureTime;
  const videos=D.researchDossiers.filter(d=>d.lecture);
  const videoNav=document.querySelector('[data-nav="videos"]');
  if(videoNav)videoNav.hidden=!videos.length;
  const videoIndex=()=>videos.length?`<a class="button secondary" href="#/videos">影音導讀（${videos.length} 部）</a>`:'';
  const videoBadge=d=>d.lecture?`<a class="lecture-badge" href="#/cards/${e(d.id)}" aria-label="觀看影音導讀 · ${e(d.title)}"><span aria-hidden="true">▶</span> 影音導讀 · ${time(d.lecture.seconds)}</a>`:'';
  function player(d){
    const v=d.lecture;
    if(!v)return '';
    // The film includes open captions. Leave the optional local text track off by
    // default and do not require CORS from the MP4 host or its redirect target.
    return `<section class="lecture" id="research-lecture" aria-labelledby="lecture-title">
      <div class="lecture-heading"><h2 id="lecture-title">影音導讀</h2><span>${time(v.seconds)} · 中文合成旁白 · 繁中字幕</span><a class="research-link" href="#/videos">全部影片</a></div>
      <video controls playsinline preload="metadata" src="${e(v.url)}" aria-label="${e(d.title)}">
        <track kind="captions" srclang="zh-Hant" label="繁體中文" src="${e(v.captions)}">
        請使用下方連結下載影片或閱讀逐字稿。
      </video>
      <p class="lecture-status" role="status" hidden></p>
      <ol class="lecture-chapters" aria-label="選擇播放章節">${v.chapters.map(c=>`<li><button type="button" data-start="${c.start}"><span>${time(c.start)}</span>${e(c.title)}</button></li>`).join('')}</ol>
      <div class="lecture-links">${localLink(v.url,'下載影片 MP4')} <a class="research-link" href="${e(v.transcript)}" target="_blank" rel="noopener">繁中逐字稿 Markdown</a> ${localLink(v.captions,'下載字幕 VTT')}</div>
    </section>`;
  }
  function bindPlayer(){
    const panel=document.getElementById('research-lecture');
    if(!panel)return;
    const video=panel.querySelector('video'),status=panel.querySelector('[role=status]');
    const buttons=Array.from(panel.querySelectorAll('[data-start]'));
    let pending=null;
    function message(text){
      status.hidden=!text;
      status.textContent=text;
    }
    function highlight(){
      const current=buttons.filter(b=>Number(b.dataset.start)<=video.currentTime).pop();
      for(const b of buttons){
        if(b===current)b.setAttribute('aria-current','true');
        else b.removeAttribute('aria-current');
      }
    }
    function failed(){message('這個瀏覽器暫時無法播放。可下載 MP4，或開啟下方逐字稿。');}
    function seek(){
      if(pending===null||video.readyState<1)return;
      video.currentTime=pending;
      pending=null;
    }
    video.addEventListener('error',failed);
    video.addEventListener('loadedmetadata',seek);
    video.addEventListener('timeupdate',highlight);
    video.addEventListener('playing',()=>message(''));
    for(const button of buttons)button.onclick=()=>{
      pending=Number(button.dataset.start);
      seek();
      video.play().catch(err=>{
        if(err.name==='NotAllowedError')message('請按播放器的播放鍵，從所選章節開始。');
        else if(err.name!=='AbortError')failed();
      });
    };
    if(video.error)failed();
    highlight();
  }
  function archive(d){
    const a=material(d);if(!a)return '';
    return `<section class="source-archive"><p class="research-kicker">LOCAL SOURCE MATERIALS</p><h3>本機來源與公開材料</h3>${d.knowledgeCard?`<p><a class="research-link" href="#/cards/${e(d.id)}">用小郭知識卡複習本題</a></p>`:''}<p>導讀與來源索引已保存。以下只收錄可再散布的指定公開材料；下載材料不代表完成原論文重現。</p>${a.files.length?`<ul>${a.files.map(f=>`<li>${localLink(f.path,f.path.split('/').pop())}<p>${e(f.description)} · ${e(f.license)}</p><details><summary>來源與 SHA-256</summary><p><a class="research-link" href="${e(C.safeUrl(f.url))}" target="_blank" rel="noopener noreferrer">官方來源</a></p><code class="source-hash">${e(f.sha256)}</code></details></li>`).join('')}</ul>`:'<p>本題保存原創導讀與來源索引；未打包外部原始資料或全文。</p>'}${a.exercise?`<h3>已執行的數值核對</h3><p>${e(a.exercise.summary)}</p><p>${localLink(a.exercise.script.path,'下載核對程式（Python）')}</p>${a.exercise.figure?`<figure class="check-figure"><a href="${e(a.exercise.figure.path)}"><img src="${e(a.exercise.figure.path)}" width="1080" height="780" loading="lazy" alt="${e(a.exercise.figure.alt)}"></a><figcaption>${e(a.exercise.figure.caption)}</figcaption></figure>`:''}`:''}${(a.notes||[]).map(n=>`<p class="research-small">${e(n)}</p>`).join('')}<div class="form-actions">${localLink('sources/global-frontier/'+d.id+'/manifest.json','本題材料清單 JSON')} ${localLink('exports/dossiers/'+d.id+'.md','完整研究導讀 Markdown')}</div></section>`;
  }
  function editionLinks(except){
    return D.globalCollections.filter(c=>c.id!==except).map(c=>`<a class="button secondary" href="#/global/${e(c.id)}">瀏覽${e(c.label)}</a>`).join('');
  }
  function homePanel(){
    const latest=D.globalCollections[0];
    return `<section class="global-feature"><div><p class="research-kicker">全球前沿精選 · ${e(latest.label)}</p>
      <h2>博士級論文導讀與原始資料核對</h2>
      <p>${e(latest.description)}</p><div class="form-actions"><a class="button" href="#/global/${e(latest.id)}">閱讀${e(latest.label)}</a>${videoIndex()}<a class="button secondary" href="#/cards">讀小郭知識卡</a>${editionLinks(latest.id)}</div></div>
      <div class="global-feature-count"><strong>${latest.count}</strong><span>本次新增導讀</span></div></section>`;
  }
  function card(d){
    const paper=d.sources.find(s=>['paper','preprint'].includes(s.type));
    return `<article class="research-card"><div class="research-card-meta"><span>${e(d.institutionName)}</span><span>${e(d.group)} · ${paper.year}</span></div>
      <h2><a href="#/frontier/${e(d.id)}">${e(d.title)}</a></h2><p>${e(d.researchQuestion)}</p>
      <div class="tags">${d.tags.slice(0,3).map(t=>`<span class="tag">${e(t)}</span>`).join('')}</div>
      <div class="research-card-foot"><span>${d.derivation.length} 步推導 · ${d.sources.length} 筆來源${material(d)?.exercise?' · 附數值核對程式':''}</span>
        <a href="${e(C.safeUrl(paper.url))}" target="_blank" rel="noopener noreferrer" aria-label="原論文 · ${e(paper.title)}">原論文</a>
        ${videoBadge(d)}${d.knowledgeCard?`<a href="#/cards/${e(d.id)}">知識卡</a>`:''}<a href="#/frontier/${e(d.id)}">閱讀導讀</a></div></article>`;
  }
  function enableFilters(ds){
    const grid=document.querySelector('#main .research-grid');
    const entries=Array.from(grid.children);
    const institutions=[...D.institutions,...D.additionalInstitutions];
    const names=new Map(institutions.map(i=>[i.id,i.nameZh||i.name]));
    const english=new Map(institutions.map(i=>[i.id,i.name]));
    names.set('ni2026-105','慕尼黑大學（LMU）');
    names.set('ni2026-083','慕尼黑工業大學（TUM）');
    names.set('ni2026-008','北京清華大學');
    names.set('ni2026-065','約翰霍普金斯大學');
    names.set('ni2026-199','亞利桑那大學');
    const counts=new Map();
    for(const d of ds)counts.set(d.institutionKey,(counts.get(d.institutionKey)||0)+1);
    const options=Array.from(counts,([id,n])=>{
      const label=names.get(id)||ds.find(d=>d.institutionKey===id).institutionName;
      return `<option value="${e(id)}">${e(label)}（${n}）</option>`;
    });
    const bar=document.createElement('div');
    bar.className='toolbar edition-filters';
    bar.innerHTML=`<div class="search-wrap"><input type="search" aria-label="搜尋本頁論文與知識卡" placeholder="搜尋主題、作者、論文或 DOI"></div>
      <select aria-label="依導讀所列主機構篩選"><option value="">全部主機構</option>${options.join('')}</select>
      <output aria-live="polite"></output>`;
    grid.before(bar);
    const search=bar.querySelector('input'),select=bar.querySelector('select');
    const index=ds.map(d=>C.normalize([d.id,d.title,d.titleEn,d.researchQuestion,d.institutionName,names.get(d.institutionKey),english.get(d.institutionKey),
      ...d.tags,d.knowledgeCard?.question,d.knowledgeCard?.answer,...(d.lecture?.chapters||[]).map(c=>c.title),
      ...d.sources.flatMap(s=>[s.title,s.url,s.doi,s.year,...s.authors])].join(' ')));
    function update(){
      const terms=C.normalize(search.value).split(/\s+/);
      let count=0;
      entries.forEach((item,i)=>{
        const match=(!select.value||ds[i].institutionKey===select.value)&&terms.every(t=>index[i].includes(t));
        item.hidden=!match;
        if(match)count++;
      });
      bar.querySelector('output').textContent=count?`顯示 ${count} / ${ds.length} 篇`:'查無結果，請更換關鍵字或主機構';
    }
    search.oninput=select.onchange=update;
    update();
  }
  function seminars(edition,ds){
    if(!edition.seminars?.length)return '';
    const byId=new Map(ds.map(d=>[d.id,d]));
    return `<details class="panel"><summary>跨論文研讀 · ${edition.seminars.length} 組討論題</summary>
      ${edition.seminars.map(s=>`<section><h2>${e(s.question)}</h2><p>${e(s.prompt)}</p>
        <ol>${s.ids.map(id=>`<li><a class="research-link" href="#/frontier/${e(id)}">${e(byId.get(id).title)}</a></li>`).join('')}</ol></section>`).join('')}</details>`;
  }
  function page(id){
    const edition=D.globalCollections.find(c=>c.id===id)||D.globalCollections[0];
    const collection=edition.id,title=e(edition.label);
    const ds=rows(collection);
    const total=field=>ds.reduce((n,d)=>n+d[field].length,0);
    document.querySelector('#main').innerHTML=`<div class="research-lead"><p class="research-kicker">全球前沿精選</p>
      <h1>${title}博士級論文導讀</h1><p>${e(edition.description)} 每一步推導附成立條件與來源。專題內可查作者隸屬、證據限制與研究實作。</p></div>
      <div class="research-stats"><div><strong>${ds.length}</strong><span>本輯導讀</span></div><div><strong>${total('derivation')}</strong><span>推導步驟</span></div><div><strong>${total('sources')}</strong><span>逐篇引用紀錄</span></div><div><strong>${total('openQuestions')}</strong><span>未解與延伸問題</span></div></div>
      <div class="form-actions"><a class="button" href="#/frontier/collection-${collection}">搜尋${title}</a>
      <a class="button secondary" href="exports/global-${collection}-papers.csv" download>下載 ${ds.length} 篇論文閱讀清單</a>
      <a class="button secondary" href="exports/global-${collection}.md" download>${title}全文 Markdown</a><a class="button secondary" href="exports/global-${collection}-sources.csv" download>${title}逐篇來源 CSV</a>
      ${videoIndex()}${editionLinks(collection)}</div>
      ${seminars(edition,ds)}
      <div class="research-grid">${ds.map(card).join('')}</div>
      <div class="form-actions"><a class="button secondary" href="exports/global-frontier.md" download>各輯完整導讀</a><a class="button secondary" href="exports/global-source-materials.zip" download>公開材料與核對程式</a><a class="button secondary" href="sources/global-frontier/manifest.json" download>材料與雜湊清單</a></div>`;
    enableFilters(ds);
  }
  function cards(id){
    const main=document.querySelector('#main');
    const videoOnly=id==='videos';
    const ds=D.researchDossiers.filter(d=>d.knowledgeCard&&(!videoOnly||d.lecture)).sort((a,b)=>
      b.collectionId.localeCompare(a.collectionId)||a.id.localeCompare(b.id));
    if(!id||videoOnly){
      const title=videoOnly?'影音導讀':'小郭知識卡';
      document.title=title+' · 愛因斯坦理科實踐學院';
      main.innerHTML=`<div class="research-lead"><h1>${title}</h1><p>${videoOnly?`共 ${ds.length} 部中文合成旁白與繁中字幕影片。可搜尋章節或論文，從知識卡分章播放、下載逐字稿，再讀完整推導。`:'每張卡從一個研究問題出發。試著先回答，再看推導、數值核對與適用條件。'}</p></div>
        <div class="form-actions">${videoOnly?'<a class="button secondary" href="#/cards">全部小郭知識卡</a>':videoIndex()+'<a class="button secondary" href="exports/xiaoguo-knowledge-cards.zip" download>下載全部 '+ds.length+' 張知識卡</a>'}</div>
        <div class="research-grid">${ds.map(d=>`<article class="research-card"><div class="research-card-meta"><span>${e(d.institutionName)}</span><span>${e(d.id)}</span></div>
          <h2><a href="#/cards/${e(d.id)}">${e(d.knowledgeCard.question)}</a></h2><p>${e(d.knowledgeCard.answer)}</p>
          ${videoBadge(d)}${videoOnly?`<div class="research-card-foot"><span>${d.lecture.chapters.length} 章</span><a href="${e(d.lecture.transcript)}">逐字稿</a><a href="#/frontier/${e(d.id)}">完整推導</a></div>`:''}</article>`).join('')}</div>`;
      enableFilters(ds);
      return;
    }
    const d=ds.find(d=>d.id===id);
    if(!d){main.innerHTML='<h1>找不到這張卡</h1><a href="#/cards">回到小郭知識卡</a>';return;}
    const k=d.knowledgeCard;
    const inputs=material(d)?.files||[];
    const refs=d.lecture?d.sources:k.sourceIds.map(id=>d.sources.find(s=>s.id===id));
    main.innerHTML=`<article class="knowledge-detail"><a class="back" href="#/cards">回到小郭知識卡</a>
      <header class="research-detail-header"><p class="research-kicker">${e(d.id)} · ${e(d.institutionName)}</p>
      <h1>${e(k.question)}</h1><p>${e(k.answer)}</p></header>
      ${player(d)}
      <section><h2>研究證據</h2><p>${e(d.results[0].claim)}</p></section>
      <section><h2>小郭逐步推理</h2><ol>${k.reasoning.map(step=>`<li>${e(step)}</li>`).join('')}</ol></section>
      ${d.lecture?`<section><details><summary>展開 ${d.derivation.length} 步公式與成立條件</summary><ol>${d.derivation.map(s=>`<li><strong>${e(s.title)}</strong><p class="card-formula">${e(s.equation)}</p><p>${e(s.reason)}</p><p>條件　${e([].concat(s.assumptions).join('、'))}</p></li>`).join('')}</ol></details></section>
      <section><h2>未解與延伸問題</h2><ul>${d.openQuestions.map(q=>`<li>${e(q.question)}（${q.kind==='author-stated'?'作者提出':'編者延伸'}）</li>`).join('')}</ul></section>`:''}
      <section><h2>可以推到哪裡</h2><p>${e(k.boundary)}</p></section>
      <section><h2>自己算一次</h2><p>${e(k.recallQuestion)}</p><details><summary>展開解答</summary><p>${e(k.recallAnswer)}</p></details></section>
      <section><h2>數值核對</h2><p>${e(d.reproduction.tableCheck.summary)}</p>${localLink(d.reproduction.tableCheck.script.path,'下載核對程式')}${inputs.length?`<details><summary>下載本題資料（${inputs.length} 份）</summary><ul>${inputs.map(f=>`<li>${localLink(f.path,f.path.split('/').pop())}<p>${e(f.description)} · ${e(f.license)}</p></li>`).join('')}</ul></details>`:''}</section>
      <section><h2>來源與查閱範圍</h2><ul>${refs.map(s=>`<li><a class="research-link" href="${e(C.safeUrl(s.url))}" target="_blank" rel="noopener noreferrer">${e(s.title)}</a><p>${e(s.status)} · ${e(s.verificationScope)}</p></li>`).join('')}</ul></section>
      <div class="form-actions"><a class="button" href="#/frontier/${e(d.id)}">閱讀完整推導與未解問題</a>${localLink('exports/xiaoguo-cards/'+ResearchCore.cardFilename(d),'下載本卡 Markdown')}</div></article>`;
    bindPlayer();
    document.title=k.question+' · 小郭知識卡';
  }
  window.GlobalUI={homePanel,page,archive,cards,player,bindPlayer,videoBadge};
})();
