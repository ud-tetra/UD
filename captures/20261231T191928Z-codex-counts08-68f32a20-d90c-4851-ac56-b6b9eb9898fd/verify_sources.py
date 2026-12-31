"""Optional read-only provenance check against a local UD mirror with the bootstrap.
No archive member is executed or written. The public 2026-10-07 snapshot is large.
"""
import json,gzip,hashlib,re,sys,tarfile
from pathlib import Path
here=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_bytes())
def verify(x,h):
    if hashlib.sha256(x).hexdigest()!=h:raise ValueError('Unexpected digest')
def run(root):
    refs=read(here/'sources.json')['sources']
    base=root/'captures'/'2026-10-07T191951Z-codex-ud-bootstrap-5170f8b8'
    z=(base/'SOURCE_INDEX.json.gz').read_bytes();verify(z,refs['Index']['sha256'])
    i={r['archive_path']:r for r in json.loads(gzip.decompress(z))['sources']}
    wanted={r['archive_path']:r['sha256'] for r in refs.values() if 'archive_path' in r}
    for k,h in wanted.items():assert i[k]['sha256']==h
    m=read(base/'MANIFEST.json')
    inv={f['path']:f for f in m['files']}
    parts,=[u['parts'] for u in m['bundles'] if u['origin']=='library']
    class Stream:
        def __init__(self):self.it=iter(parts);self.data=b'';self.pos=0
        def read(self,n):
            while len(self.data)-self.pos<n:
                p=next(self.it,None)
                if p is None:break
                if not (root/p).resolve().is_relative_to(base.resolve()):raise ValueError('Path outside source')
                block=(root/p).read_bytes()
                verify(block,inv[p]['sha256'])
                self.data=self.data[self.pos:]+block;self.pos=0
            b=self.data[self.pos:self.pos+n];self.pos+=len(b);return b
    seen=set()
    with tarfile.open(fileobj=Stream(),mode='r|gz',bufsize=65536) as tar:
        for v in tar:
            if v.name not in wanted:continue
            assert v.isfile() and v.size==i[v.name]['size_bytes']
            data=tar.extractfile(v).read()
            verify(data,wanted[v.name]);seen.add(v.name)
            if v.name==refs['Old']['archive_path']:
                out={}
                for name,block in re.findall(r'^### (\w\d+) — [^\n]+\n(.*?)(?=^###? |\Z)',data.decode(),re.S|re.M):
                    out[name]={col:re.search(r'^- \*\*'+col+r':\*\* (.*)$',block,re.M)[1] for col in ('Origin','Depends on')}
                assert out==read(here/'ancestry.json')
    assert seen==set(wanted)
    print('Verified',len(seen),'historical members and',len(out),'early receipt transcriptions')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    run(Path(sys.argv[1]))
