import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {execFileSync} from 'node:child_process';
import {validate} from './validate.mjs';
import {lectureFiles} from './lectures.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const data=validate();
if(!fs.existsSync(path.join(root,'dist/index.html')))throw new Error('Run npm run build first');
execFileSync('python3',['-c',`
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib, shutil
root=Path('.')
name='Einstein_Science_Academy_v${data.version}'
dest=root/name
if dest.exists(): shutil.rmtree(dest)
dest.mkdir()
allowed=['index.html','.nojekyll','.gitignore','.gitattributes','README.md','package.json','assets','data','docs','exports','practices','reproductions','reports','sources','scripts','tests','.github']
for namepart in allowed:
    p=root/namepart
    if p.is_dir(): shutil.copytree(p,dest/namepart,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store'))
    elif p.exists(): shutil.copy2(p,dest/namepart)
for file in ${JSON.stringify(lectureFiles(data.researchDossiers))}:
    (dest/file).parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(root/file,dest/file)
for image in ['batch01-v4-desktop.jpg','batch01-v4-mobile.jpg','global-v4.1-desktop.jpg','global-v4.1-mobile.jpg']:
    p=root/'artifacts'/image
    if p.exists():
        (dest/'artifacts').mkdir(exist_ok=True)
        shutil.copy2(p,dest/'artifacts'/image)
manifest=[]
for p in sorted(dest.rglob('*')):
    if p.is_file(): manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(dest).as_posix())
(dest/'SHA256SUMS.txt').write_text('\\n'.join(manifest)+'\\n')
archive=root/(name+'.zip')
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
    for p in sorted(dest.rglob('*')):
        if p.is_file(): z.write(p,p.as_posix())
with ZipFile(archive) as z:
    assert z.testzip() is None
    assert name+'/index.html' in z.namelist()
(root/(name+'.sha256')).write_text(hashlib.sha256(archive.read_bytes()).hexdigest()+'  '+archive.name+'\\n')
print(str(archive)+' ('+str(archive.stat().st_size)+' bytes)')
print(str(dest))
`],{cwd:root,stdio:'inherit'});
