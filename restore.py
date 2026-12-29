from pathlib import Path
import json, hashlib, shutil, sys
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
def restore(files, root):
    for name in ('full','scaler'):
        out=root/name
        if out.exists() and '--check' not in sys.argv: raise FileExistsError(out)
        changed={}
        for dest,(source,before,after,ops) in json.loads(files['patches/'+name+'.json']).items():
            text=(root/'kgce'/source).read_text(encoding='utf-8-sig')
            if sha(text)!=before: raise ValueError('KGCE version mismatch: '+source)
            lines=text.splitlines(True)
            for i,j,add in reversed(ops):lines[i:j]=add
            result=''.join(lines)
            if sha(result)!=after:raise ValueError(dest)
            changed[dest]=result
        for key,value in files.items():
            if key.startswith('overlay/'+name+'/'):changed[key.split('/',2)[2]]=value
        if '--check' in sys.argv:
            print(name,len(changed),'OK')
            continue
        out.mkdir()
        if name=='full':
            for folder in ('src','assets'):shutil.copytree(root/'kgce'/folder,out/folder)
        else:
            for rel in ('src/atlas/display','src/atlas/display.rs','src/terrain/formats.rs','src/terrain/art/grid.rs','src/terrain/art/stpx.rs'):
                p=out/rel
                p.parent.mkdir(parents=True,exist_ok=True)
                src=root/'kgce'/rel
                if src.is_dir():shutil.copytree(src,p)
                else:shutil.copyfile(src,p)
        for f in ('Cargo.toml','Cargo.lock'):shutil.copyfile(root/'kgce'/f,out/f)
        for rel,value in changed.items():
            p=out/rel
            p.parent.mkdir(exist_ok=True,parents=True)
            p.write_text(value,encoding='utf8')
if __name__=='__main__':
    restore({p.as_posix():p.read_text(encoding='utf8') for d in ('patches','overlay') for p in Path(d).rglob('*') if p.is_file()},Path('work'))
