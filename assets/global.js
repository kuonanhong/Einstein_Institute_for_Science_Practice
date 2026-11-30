(function(){
  'use strict';
  const D=window.ACADEMY_DATA,C=window.AcademyCore,e=C.esc;
  const rows=collection=>D.researchDossiers.filter(d=>d.collectionId===collection);
  const material=d=>D.sourceArchives.find(a=>a.dossierId===d.id);
  const localLink=(path,label)=>`<a class="research-link" href="${e(path)}" download>${e(label)}</a>`;
  function archive(d){
    const a=material(d);if(!a)return '';
    return `<section class="source-archive"><p class="research-kicker">LOCAL SOURCE MATERIALS</p><h3>本機來源與公開材料</h3><p>導讀與來源索引已保存。以下只收錄可再散布的指定公開材料；下載材料不代表完成原論文重現。</p>${a.files.length?`<ul>${a.files.map(f=>`<li>${localLink(f.path,f.path.split('/').pop())}<p>${e(f.description)} · ${e(f.license)}</p><details><summary>來源與 SHA-256</summary><p><a class="research-link" href="${e(C.safeUrl(f.url))}" target="_blank" rel="noopener noreferrer">官方來源</a></p><code class="source-hash">${e(f.sha256)}</code></details></li>`).join('')}</ul>`:'<p>本題保存原創導讀與來源索引；未打包外部原始資料或全文。</p>'}${a.exercise?`<h3>已執行的數值核對</h3><p>${e(a.exercise.summary)}</p><p>${localLink(a.exercise.script.path,'下載核對程式（Python）')}</p>`:''}${(a.notes||[]).map(n=>`<p class="research-small">${e(n)}</p>`).join('')}<div class="form-actions">${localLink('sources/global-frontier/'+d.id+'/manifest.json','本題材料清單 JSON')} ${localLink('exports/dossiers/'+d.id+'.md','完整研究導讀 Markdown')}</div></section>`;
  }
  function homePanel(){
    const latest=rows('G02');
    return `<section class="global-feature"><div><p class="research-kicker">全球前沿精選 · 第二輯</p>
      <h2>九所大學與三家研究機構的博士級導讀</h2>
      <p>從柏克萊、巴黎理工到北京大學，逐篇查閱論文、推導與未解問題。第二輯另收勞倫斯柏克萊國家實驗室、CERN 與阿貢國家實驗室的合作研究。</p>
      <div class="form-actions"><a class="button" href="#/global/G02">閱讀第二輯</a><a class="button secondary" href="#/global/G01">瀏覽第一輯</a></div></div>
      <div class="global-feature-count"><strong>${latest.length}</strong><span>本次新增導讀</span></div></section>`;
  }
  function card(d){
    return `<article class="research-card"><div class="research-card-meta"><span>${e(d.institutionName)}</span><span>${e(d.group)}</span></div>
      <h2><a href="#/frontier/${e(d.id)}">${e(d.title)}</a></h2><p>${e(d.researchQuestion)}</p>
      <div class="tags">${d.tags.slice(0,3).map(t=>`<span class="tag">${e(t)}</span>`).join('')}</div>
      <div class="research-card-foot"><span>${d.derivation.length} 步推導 · ${d.sources.length} 筆來源${material(d)?.exercise?' · 附數值核對程式':''}</span><a href="#/frontier/${e(d.id)}">閱讀導讀</a></div></article>`;
  }
  function page(id){
    const collection=id==='G01'?'G01':'G02';
    const latest=collection==='G02';
    const ds=rows(collection);
    const total=field=>ds.reduce((n,d)=>n+d[field].length,0);
    const title=latest?'第二輯':'第一輯';
    document.querySelector('#main').innerHTML=`<div class="research-lead"><p class="research-kicker">全球前沿精選</p>
      <h1>${title}博士級論文導讀</h1><p>${latest?'史丹佛、柏克萊、巴黎理工、TUM、LMU、東京、大阪、清華及北京大學各選一篇，另收三家研究機構的合作論文。':'九所大學的十個研究選題，涵蓋量子多體、湖面遙測與材料科學等領域。'} 每一步推導附成立條件與來源。專題內可查作者隸屬、證據限制與研究實作。</p></div>
      <div class="research-stats"><div><strong>${ds.length}</strong><span>本輯導讀</span></div><div><strong>${total('derivation')}</strong><span>推導步驟</span></div><div><strong>${total('sources')}</strong><span>逐篇引用紀錄</span></div><div><strong>${total('openQuestions')}</strong><span>未解與延伸問題</span></div></div>
      <div class="form-actions"><a class="button" href="#/frontier/collection-${collection}">搜尋${title}</a>
      ${latest?'<a class="button secondary" href="exports/global-G02.md" download>第二輯全文 Markdown</a><a class="button secondary" href="exports/global-G02-sources.csv" download>第二輯逐篇來源 CSV</a>':''}
      <a class="button secondary" href="#/global/${latest?'G01':'G02'}">前往${latest?'第一輯':'第二輯'}</a></div>
      <div class="research-grid">${ds.map(card).join('')}</div>
      <div class="form-actions"><a class="button secondary" href="exports/global-frontier.md" download>兩輯完整導讀</a><a class="button secondary" href="exports/global-source-materials.zip" download>公開材料與核對程式</a><a class="button secondary" href="sources/global-frontier/manifest.json" download>材料與雜湊清單</a></div>`;
  }
  window.GlobalUI={homePanel,page,archive};
})();
