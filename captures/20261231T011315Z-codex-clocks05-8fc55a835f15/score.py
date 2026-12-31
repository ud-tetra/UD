"""Blind voltage scorer. Standard library only. Hardware records require human review."""
from pathlib import Path
from math import sqrt,cos,sin,isfinite,pi
from collections import Counter
import json,csv,hashlib,sys,io,re
HERE=Path(__file__).resolve().parent
LABELS=('coupled','disconnected','hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,reason):
    if not ok:raise ValueError(reason)
def number(x):
    require(type(x) in (float,int) and isfinite(x),'invalid numeric field')
    return x
def readfile(base,name,digest):
    require(isinstance(name,str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.-]*',name),'invalid file name')
    p=base/name
    require(not p.is_symlink() and p.is_file(),'missing evidence')
    b=p.read_bytes()
    require(len(b)>0 and sha(b)==digest,'digest mismatch')
    return b
def parse(raw):
    it=csv.reader(io.StringIO(raw.decode('utf-8-sig')),strict=True)
    require(next(it,None)==['time_s','v1_V','v2_V'],'wrong columns')
    data=[]
    for row in it:
        require(len(row)==3,'row width')
        t,x,y=map(float,row)
        require(all(map(isfinite,(t,x,y))),'invalid row')
        require(t>data[-1][0] if data else t==0,'time order or epoch')
        data.append((t,x,y))
    require(len(data)>1,'truncated')
    return data
def truth(s,arm):
    if arm=='chain':
        p=(1+sqrt(5))/2
        v=((1,p,p,1),(p,1,-1,-p),(p,-1,-1,p),(1,-p,p,-1))
        w=(sqrt(4-p),sqrt(5-p),sqrt(3+p),sqrt(4+p))
        u,r=2+4*p,2*p-4
        return tuple(sum(Q*row[j]*cos(a*s) for row,a,Q in zip(v,w,(u,u,r,-r)))/(2+2*p*p) for j in [0,1])
    if arm=='hold':return cos(s*sqrt(2))+sqrt(2)*sin(s*sqrt(2)),0.
    c=cos(s*sqrt(5));z=sin(s*sqrt(5))/sqrt(5)
    q=3*(1-c)/5 if arm=='disconnected' else 0
    return c+2*z+q,3*z-q
def counts(v):
    sign=1;n=0
    for x in v:
        if sign*x<=-1/8:
            n+=1;sign=-sign
    return n
def measure(rows,test,k,V,T,err):
    require(test in ['chain','transfer'],'unknown test')
    require(type(k)==int and abs(k) in ((1,) if test=='chain' else (1,9,11)),'level')
    require(V>0 and T>0 and 0<=err<=(1/16 if test=='chain' else 1/32),'calibration gate')
    s=[t/T for t,x,y in rows];a=[x/(V*k) for t,x,y in rows];b=[y/(V*k) for t,x,y in rows]
    require(all(map(isfinite,s+a+b)),'nonfinite normalization')
    def maximum_error(arm):
        return max(max(abs(v-u) for v,u in zip((x,y),truth(t,arm))) for t,x,y in zip(s,a,b))
    if test=='chain':
        require(len(s)==769 and max(abs(t-i/32) for i,t in enumerate(s))<1e-9,'chain grid')
        ticks=[counts(a),counts(b)]
        error=maximum_error('chain')
        return dict(label='chain' if ticks==[14,12] and error<=err else 'reject',counts=ticks,max_error=error)
    require(1.6<=s[-1]<=1.8 and max(y-x for x,y in zip(s,s[1:]))<=1/32+1e-12,'transfer window')
    b=[-y for y in b];d=[x+y for x,y in zip(a,b)]
    peak=max(d);idx=d.index(peak)
    j=next((i for i in range(idx+1,len(s)) if d[i]<=1),None)
    ans=dict(label='reject',peak=peak,return_index=j)
    if j is None:return ans
    ans.update(return_a=a[j],return_b=b[j])
    choices=[]
    for arm in LABELS:
        p=sqrt(3 if arm=='hold' else 6)
        if p-5/32<=peak<=p+1/16 and abs(a[j]-int(arm!='coupled'))<=(9/32 if arm=='hold' else 7/32):
            choices.append(arm)
    if len(choices)!=1:return ans
    arm=choices[0]
    ans['feature']=arm
    ans['max_error']=maximum_error(arm)
    if ans['max_error']<=err:ans['label']=arm
    return ans
def design():
    return Counter([(label,k) for label in LABELS for k in (1,-1,9,-9,11,-11)]+[('chain',1),('chain',-1)])
def score(root):
    root=Path(root)
    raw=(root/'block.json').read_bytes();meta=json.loads(raw)
    kind=meta['source']
    require(kind in ['synthetic','hardware'],'source')
    require(sha((HERE/'BENCH.md').read_bytes())==meta['protocol_sha256'],'protocol mismatch')
    require(re.fullmatch('[0-9a-f]{64}',meta['key_sha256']),'missing key hash')
    require(meta['qualified'] is True,'not qualified')
    require(len(meta['trials'])==20,'incomplete roster')
    if kind=='hardware':
        for k in ('raw_archive','calibration','precommit'):
            rec=meta[k];readfile(root,rec['name'],rec['sha256'])
        require(len({meta[k]['sha256'] for k in ('raw_archive','calibration','precommit')})==3,'duplicate evidence')
    V=number(meta['V_unit_V']);T=number(meta['T0_s'])
    trials={};seen=set();seen_hash=set()
    for r in meta['trials']:
        i=r['id']
        require(isinstance(i,str) and re.fullmatch('[A-Za-z0-9_-]+',i) and i not in trials,'trial ID')
        require(r['name'] not in seen and r['sha256'] not in seen_hash,'duplicate trace')
        seen.add(r['name']);seen_hash.add(r['sha256'])
        require(r['clipped'] is False and r['launch_verified'] is True,'launch or saturation failure')
        data=parse(readfile(root,r['name'],r['sha256']))
        result=measure(data,r['test'],r['k'],V,T,number(r['bound']))
        trials[i]=dict(result,k=r['k'],test=r['test'])
    return dict(source=kind,block_sha256=sha(raw),key_sha256=meta['key_sha256'],physical_promotion=0,
        status='BLIND_FEATURES_ONLY',trials=trials)
def reveal(scores,keybytes):
    require(sha(keybytes)==scores['key_sha256'],'uncommitted key')
    key=json.loads(keybytes)
    require(set(key)==set(scores['trials']),'key roster')
    matrix=Counter((key[i],r['k']) for i,r in scores['trials'].items())
    require(matrix==design(),'unbalanced key')
    bad=[i for i,r in scores['trials'].items() if key[i]!=r['label']]
    return dict(status='FAIL' if bad else ('SYNTHETIC_PASS' if scores['source']=='synthetic' else 'MATCH_PENDING_INDEPENDENT_REVIEW'),
                mismatches=bad,physical_promotion=0)
def main():
    if len(sys.argv)==3 and sys.argv[1]=='blind':
        value=score(Path(sys.argv[2]))
    elif len(sys.argv)==5 and sys.argv[1]=='reveal':
        scores=score(Path(sys.argv[2]))
        require(scores==json.loads(Path(sys.argv[3]).read_text()),'blind result changed')
        value=reveal(scores,Path(sys.argv[4]).read_bytes())
    else:raise ValueError('Usage: score.py blind DIR or score.py reveal DIR locked.json KEY')
    print(json.dumps(value,indent=2,sort_keys=True,allow_nan=False))
if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,TypeError,OSError,OverflowError,ZeroDivisionError,csv.Error) as ex:
        print(json.dumps(dict(status='INCONCLUSIVE',reason=str(ex),physical_promotion=0)))
        sys.exit(2)
