import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import {createRequire} from 'node:module';
import {attachLectures,lectureFiles} from '../scripts/lectures.mjs';

const require=createRequire(import.meta.url);
const R=require('../assets/research-core.js'),C=require('../assets/core.js');
const id='G10-016',url='lectures/'+id+'.mp4';
const card=()=>structuredClone(require('../data/global-round10-americas.json')[0]);
const site='https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/';
const entry={id,url,seconds:97.4,chapters:[{title:'研究問題',start:0},{title:'推導 <假設>',start:65.5}]};
function fixture(t){
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'academy-lectures-'));
  t.after(()=>fs.rmSync(dir,{recursive:true,force:true}));
  for(const name of ['data','lectures'])fs.mkdirSync(path.join(dir,name));
  const write=(file,text)=>fs.writeFileSync(path.join(dir,file),text);
  write(url,'fixture');
  write('lectures/'+id+'.md','# 逐字稿');
  write('lectures/'+id+'.vtt','WEBVTT\n\n00:00:00.000 --> 00:00:01.000\n問題\n');
  const load=(entries=[entry])=>{
    write('data/lecture-videos.json',JSON.stringify(entries));
    const d=card();
    d.reproduction.tableCheck={summary:'已核算',script:{path:'check.py'}};
    attachLectures(dir,[d]);
    return d;
  };
  return {load,write};
}
test('local and remote videos yield portable card and dossier links, with only indexed assets packaged',t=>{
  const {load}=fixture(t);
  for(const file of [url,'https://example.org/video.mp4']){
    const d=load([{...entry,url:file}]);
    const links=['lectures/'+id+'.md','lectures/'+id+'.vtt'];
    assert.deepEqual(lectureFiles([d]).sort(),(file===url?[...links,url]:links).sort());
    for(const md of [R.knowledgeCardMarkdown(d),R.markdown(d)]){
      for(const link of [...links,file])assert.ok(md.includes(new URL(link,site).href));
      assert.match(md,/1:05 推導/);
    }
  }
  const plain=load([]);
  assert.doesNotMatch(R.knowledgeCardMarkdown(plain),/影音導讀/);
  assert.deepEqual(lectureFiles([plain]),[]);
});
test('lecture validation rejects duplicate IDs, unsafe media, unordered chapters and absent captions',t=>{
  const {load,write}=fixture(t);
  assert.throws(()=>load([entry,entry]),/duplicate/);
  for(const url of ['../hidden.mp4','javascript:alert(1)','http://example.org/film.mp4'])assert.throws(()=>load([{...entry,url}]),/HTTPS/);
  assert.throws(()=>load([{...entry,chapters:entry.chapters.slice().reverse()}]),/chapter/);
  assert.throws(()=>load([{...entry,seconds:65.5}]),/chapter/);
  write('lectures/'+id+'.vtt','WEBVTT');
  assert.throws(()=>load(),/captions/);
});
test('player uses open captions, escapes titles, and honours a chapter chosen before metadata arrives',t=>{
  const d=fixture(t).load();
  const events={},status={},buttons=d.lecture.chapters.map(({start})=>({
    dataset:{start:String(start)},setAttribute(k,v){this[k]=v;},removeAttribute(k){delete this[k];}
  }));
  const video={readyState:0,currentTime:0,addEventListener:(name,fn)=>{events[name]=fn;},play:async()=>{}};
  const panel={querySelector:s=>s==='video'?video:status,querySelectorAll:()=>buttons};
  const document={querySelector:()=>null,getElementById:()=>panel};
  const window={ACADEMY_DATA:{researchDossiers:[d]},AcademyCore:C};
  vm.runInNewContext(fs.readFileSync(new URL('../assets/global.js',import.meta.url),'utf8'),{window,document,ResearchCore:R});
  const ui=window.GlobalUI,html=ui.player(d);
  assert.match(html,/controls playsinline/);
  assert.match(html,/srclang="zh-Hant"/);
  assert.match(html,/推導 &lt;假設&gt;/);
  assert.doesNotMatch(html,/crossorigin|<track[^>]+ default|autoplay/i);
  assert.equal(ui.player({}),'');
  ui.bindPlayer();
  buttons[1].onclick();
  assert.equal(video.currentTime,0);
  video.readyState=1;
  events.loadedmetadata();
  events.timeupdate();
  assert.equal(video.currentTime,65.5);
  assert.equal(buttons[1]['aria-current'],'true');
  events.error();
  assert.equal(status.hidden,false);
  assert.match(status.textContent,/下載 MP4/);
});

test('each G10 card includes its film, full derivations, open questions and all sources',()=>{
  const root=new URL('../',import.meta.url);
  const records=JSON.parse(fs.readFileSync(new URL('data/lecture-videos.json',root)));
  assert.equal(records.length,53);
  const ids=new Set(records.map(r=>r.id));
  const notes=Object.assign({},...['americas','china','europe','international','japan'].map(region=>
    JSON.parse(fs.readFileSync(new URL('data/lecture-'+region+'.json',root)))));
  for(const region of ['americas','china','europe','international','japan']){
    for(const d of JSON.parse(fs.readFileSync(new URL('data/global-round10-'+region+'.json',root)))){
      assert.ok(ids.delete(d.id));
      assert.equal(notes[d.id].length,d.derivation.length);
      const lecture=records.find(r=>r.id===d.id);
      assert.equal(lecture.chapters.length,8);
      const transcript=fs.readFileSync(new URL('lectures/'+d.id+'.md',root),'utf8');
      for(const text of notes[d.id])assert.ok(transcript.includes(text),d.id+' spoken derivation');
      d.lecture={...lecture,transcript:'lectures/'+d.id+'.md',captions:'lectures/'+d.id+'.vtt'};
      d.reproduction.tableCheck=JSON.parse(fs.readFileSync(new URL('sources/global-frontier/'+d.id+'/manifest.json',root))).exercise;
      const md=R.knowledgeCardMarkdown(d);
      for(const text of [...d.derivation.map(s=>s.equation),...d.openQuestions.map(q=>q.question),...d.sources.map(s=>s.url),site+lecture.url])
        assert.ok(md.includes(text),d.id+' missing '+text);
      assert.ok(md.length<40000);
    }
  }
  assert.equal(ids.size,0);
});
