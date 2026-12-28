"""Validate new submissions without executing files in the submission."""
from pathlib import Path
import argparse, hashlib, json, math, os, re, struct, sys
from urllib.parse import urlsplit

# Expanded triangles, bytes, visible primitive calls, materials
LIMITS = {'prop':(1000,128*1024,4,4),'building':(5000,512*1024,8,6),
          'landmark':(25000,2*1024**2,16,12),'site':(80000,5*1024**2,32,16)}
def require(ok, reason):
    if not ok: raise ValueError(reason)
def measure(b):
    require(28<len(b)<=5*1024**2,'GLB must be at most 5 MiB')
    magic,version,size,n,typ=struct.unpack_from('<4sIII4s',b)
    require((magic,version,size,typ)==(b'glTF',2,len(b),b'JSON') and 0<n<=1048576 and n%4==0,'Invalid GLB header or JSON larger than 1 MiB')
    d=json.loads(b[20:20+n].decode('utf8'),parse_constant=lambda v:require(False,'Nonfinite JSON'))
    m,typ=struct.unpack_from('<I4s',b,20+n)
    require(typ==b'BIN\0' and 28+n+m==len(b) and m%4==0,'One embedded BIN chunk required')
    require(d['asset']['version']=='2.0' and len(d['scenes'])==len(d['buffers'])==1,'Use glTF 2 with one scene and one buffer')
    require('uri' not in d['buffers'][0] and 0<=m-d['buffers'][0]['byteLength']<=3,'External data or incorrect BIN length')
    require(not any(d.get(k) for k in ('extensionsUsed','extensionsRequired','animations','skins','textures','images','cameras')),'Submit static core geometry with flat colors')
    require(not re.search(rb'(?:/Users/|/home/|file://|"uri"\s*:|"extensions"\s*:)',b[20:20+n]),'Remove paths and unsupported extensions')
    ac,views,nodes,meshes=d['accessors'],d['bufferViews'],d['nodes'],d['meshes']
    require(0<len(nodes)<=256 and len(meshes)<=64,'Too many nodes or meshes')
    for v in views:
        require(v['buffer']==0 and 0<=v.get('byteOffset',0)<v.get('byteOffset',0)+v['byteLength']<=m,'Buffer view outside BIN')
    data=memoryview(b)[28+n:]
    def get(i,kind):
        require(type(i)==int and 0<=i<len(ac),'Invalid accessor')
        a=ac[i];c=a['count'];vi=a['bufferView']
        require(0<=vi<len(views) and 'sparse' not in a and type(c)==int and 0<c<=240000,'Invalid count or view')
        v=views[vi];fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']]
        require((kind=='index'and a['type']=='SCALAR'and fmt!='f') or
          (kind=='color'and a['type']in ('VEC3','VEC4')and(fmt=='f'or (fmt in 'BH'and a.get('normalized')))) or
          (kind=='vector'and a['type']=='VEC3'and fmt=='f'),'Incorrect attribute encoding')
        s=struct.Struct('<'+fmt*{'VEC3':3,'VEC4':4,'SCALAR':1}[a['type']])
        pos=a.get('byteOffset',0);stride=v.get('byteStride',s.size)
        require(s.size<=stride<=252 and pos>=0 and pos+stride*(c-1)+s.size<=v['byteLength'],'Attribute out of bounds')
        return c,(s.unpack_from(data,v.get('byteOffset',0)+pos+j*stride) for j in range(c))
    materials=d.get('materials',[])
    for mat in materials:
        require(mat.get('alphaMode','OPAQUE')=='OPAQUE','Avoid transparency')
    seen=set();faces=calls=0;used=set()
    def visit(i):
        nonlocal faces,calls
        require(type(i)==int and 0<=i<len(nodes) and i not in seen,'Cycle or invalid node')
        seen.add(i);node=nodes[i]
        require(not any(k in node for k in ('skin','weights','camera')),'Invalid static node')
        if 'mesh'in node:
            mid=node['mesh'];require(0<=mid<len(meshes),'Invalid mesh')
            used.add(mid)
            for p in meshes[mid]['primitives']:
                calls+=1
                require(calls<=32 and p.get('mode',4)==4 and not p.get('targets'),'Use triangles and at most 32 draw calls')
                attrs=p['attributes']
                require({'POSITION','NORMAL'}<=set(attrs)<={'POSITION','NORMAL','COLOR_0'},'Supply positions and normals. Remove unused attributes.')
                require('material' not in p or 0<=p['material']<len(materials),'Bad material index')
                cnt,ps=get(attrs['POSITION'],'vector')
                q,ns=get(attrs['NORMAL'],'vector')
                require(cnt==q,'Normal count mismatch')
                if 'indices'in p:
                    count,indices=get(p['indices'],'index')
                    require(all(v[0]<cnt for v in indices),'Out-of-range index')
                else:count=cnt
                require(count%3==0,'Incomplete triangle')
                faces+=count//3
                require(faces<=80000,'More than 80,000 triangles after instancing')
                require(all(all(math.isfinite(t)and abs(t)<=25000 for t in v)for v in ps),'Nonfinite or non-local positions')
                require(all(.94<=sum(t*t for t in v)<=1.06 for v in ns),'Normals must have unit length')
                if 'COLOR_0'in attrs:
                    nc,cs=get(attrs['COLOR_0'],'color')
                    require(nc==cnt and all(all(math.isfinite(t)for t in v)for v in cs),'Invalid colors')
        for c in node.get('children',[]):visit(c)
    for i in d['scenes'][0]['nodes']:visit(i)
    require(faces and len(seen)==len(nodes) and len(used)==len(meshes),'Empty model or unreachable geometry')
    return faces,len(b),calls,len(materials)

def check(folder):
    folder=Path(folder);ident=folder.name
    require(not folder.is_symlink() and re.fullmatch('[a-z][a-z0-9-]{3,71}',ident),'Use a lowercase hyphenated ID')
    files={'model.glb':5*1024**2,'model.json':8192,'preview.jpg':200*1024}
    require(set(p.name for p in folder.iterdir())==set(files),'Include only model.glb, model.json and preview.jpg')
    for name,cap in files.items():
        p=folder/name
        require(not p.is_symlink() and p.is_file() and 0<p.stat().st_size<=cap,'Invalid or oversized '+name)
    a=json.loads((folder/'model.json').read_text('utf-8'))
    fields=['name','city','category','author','sources','license','tier','accuracy']
    require(set(a)==set(fields+['id','at','units','axes']),'Use the documented metadata fields')
    for k in fields:require(isinstance(a[k],str)and 0<len(a[k].strip())<= (1400 if k=='sources'else 110)and a[k].isprintable(),'Invalid '+k)
    require(a['id']==ident and a['units']=='m'and a['axes']=='east-up-south','Check id, units and axes')
    lat,lon=a['at']
    require(32.65<=lat<=34.72 and -113.3<=lon<=-110.5,'Outside project bounds, use latitude then longitude')
    require(a['license']=='CC-BY-4.0','Geographic derivatives require a separate rights review first')
    require(urlsplit(a['sources']).scheme=='https'and urlsplit(a['sources']).hostname,'Start sources with an HTTPS reference')
    jpg=(folder/'preview.jpg').read_bytes()
    require(jpg[:3]==b'\xff\xd8\xff'and jpg[-2:]==b'\xff\xd9'and b'Exif\x00'not in jpg,'Use JPEG without EXIF')
    from PIL import Image
    with Image.open(folder/'preview.jpg')as im:
        require(im.format=='JPEG' and im.size==(900,600),'Use a 900 by 600 JPEG')
        im.load()
    b=(folder/'model.glb').read_bytes();metrics=measure(b)
    for actual,limit,label in zip(metrics,LIMITS[a['tier']],['triangles','bytes','draws','materials']):
        require(actual<=limit,f'{actual} {label} exceeds {limit} for {a["tier"]}')
    a.update(id='community-'+ident,pack='community',key='community/'+ident,triangles=metrics[0],bytes=metrics[1],
             sha256=hashlib.sha256(b).hexdigest(),basis=a['accuracy'])
    return a

def run():
    cli=argparse.ArgumentParser()
    cli.add_argument('folder',nargs='?')
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    folders=[Path(args.folder)] if args.folder else sorted(Path('contributions').iterdir())
    rows=[];seen=set()
    for p in folders:
        if p.name=='README.md':continue
        a=check(p)
        require(a['sha256'] not in seen,'Duplicate GLB')
        seen.add(a['sha256']);rows.append(a)
        print(p,a['triangles'],'triangles',a['bytes'],'bytes')
        if args.out:
            for file,sub,ext in [('model.glb','models','glb'),('preview.jpg','preview','jpg')]:
                dest=args.out/sub/(a['key']+'.'+ext)
                dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((p/file).read_bytes())
    if args.out:(args.out/'community.json').write_text(json.dumps(rows,ensure_ascii=False,allow_nan=False))
    print(len(rows),'validated')
if __name__=='__main__':
    try:run()
    except Exception as e:sys.exit(f'Submission failed: {type(e).__name__} {e}')
