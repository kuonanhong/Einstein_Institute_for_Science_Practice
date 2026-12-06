import fs from 'node:fs';
import path from 'node:path';

// Attach the same validated record to every representation of its dossier.
export function attachLectures(root,dossiers){
  const index=path.join(root,'data','lecture-videos.json');
  if(!fs.existsSync(index))return;
  const entries=JSON.parse(fs.readFileSync(index,'utf8'));
  if(!Array.isArray(entries))throw new Error('lecture-videos.json must contain an array');
  const byId=new Map(dossiers.map(d=>[d.id,d]));
  for(const {id,url,seconds,chapters} of entries){
    const d=byId.get(id);
    if(!d?.knowledgeCard||!/^[\w-]+$/.test(id)||d.lecture)throw new Error('Unknown or duplicate lecture card '+id);
    const local=typeof url==='string'&&/^(?:[\w-]+\/)*[\w.-]+\.mp4$/i.test(url);
    if(local){
      const media=fs.lstatSync(path.join(root,url));
      if(!media.isFile()||!media.size)throw new Error(id+' missing local MP4');
    }else if(typeof url!=='string'||!/^https:\/\/[^\s<>]+$/.test(url)||!new URL(url).hostname)throw new Error(id+' needs a public HTTPS video URL or a relative MP4 path');
    if(!(Number.isFinite(seconds)&&seconds>0&&Array.isArray(chapters)&&chapters.length))throw new Error(id+' invalid lecture duration or chapters');
    let last=-1;
    for(const {title,start} of chapters){
      if(typeof title!=='string'||!title.trim()||!Number.isFinite(start)||start<0||start<=last||start>=seconds)throw new Error(id+' invalid lecture chapter '+title);
      last=start;
    }
    const captions='lectures/'+id+'.vtt',transcript='lectures/'+id+'.md';
    const vtt=fs.readFileSync(path.join(root,captions),'utf8').trim();
    if(!/^WEBVTT(?:\s|$)/.test(vtt)||!vtt.includes('-->'))throw new Error(id+' missing WebVTT captions');
    if(!fs.readFileSync(path.join(root,transcript),'utf8').trim())throw new Error(id+' empty transcript');
    d.lecture={url,seconds,chapters,captions,transcript};
  }
}

export function lectureFiles(dossiers){
  return [...new Set(dossiers.flatMap(({lecture:v})=>v?
    [v.transcript,v.captions,...(v.url.startsWith('https://')?[]:[v.url])]:[]))];
}
