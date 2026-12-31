"""Parse historical literals without evaluating text or changing their bytes."""
import csv,hashlib,json,re
from pathlib import Path
from collections import Counter
from math import factorial
import sympy as s
from itertools import combinations as comb,product
here=Path(__file__).resolve().parent

def read(name):return (here/name).read_text(encoding='utf-8')
def load(name):return json.loads(read(name))
def digest(name):return hashlib.sha256((here/name).read_bytes()).hexdigest()

def recover():
    cols='id symbol exact_form claim_bin status next_gate'.split()
    items={}
    for line in read('ledger_v0.39.md').splitlines():
        if not re.match(r'^\| [A-Z]+\d+ ',line):continue
        row=[x.strip() for x in re.split(r'(?<!\\)\|',line)[1:-1]]
        assert len(row)==6 and row[0] not in items and all(row)
        items[row[0]]=dict(zip(cols,row))
    assert len(items)==235
    later={}; changed={}
    for v,n,tag in [('39',235,'L'),('85',723,'Site85'),('86',738,'Site86')]:
        name='ledger_v0.'+v+('.md' if v=='39' else '.json')
        assert digest(name)==load('sources.json')['sources'][tag]['sha256']
        if v=='39':continue
        j=load(name); m={r['id']:r for r in j['rows']}
        assert len(m)==len(j['rows'])==j['typed_objects']==n and not j['physical_promotion']
        assert items.keys()<=m.keys()
        later[v]=m
        deltas={i:{k:[r[k],m[i][k]] for k in cols if r[k]!=m[i][k]} for i,r in items.items()}
        changed[v]={i:d for i,d in deltas.items() if d}
    assert changed['85']==changed['86']
    assert set(changed['86'])=={'G05','G06','Q35','Q136','Q137','Q139'}
    assert {i for i,d in changed['86'].items() if 'exact_form' in d}=={'G05','G06'}
    assert all(not ({'symbol','claim_bin'} & d.keys()) for d in changed['86'].values())
    assert all(later['85'][i][k]==later['86'][i][k] for i in items for k in cols)
    a=load('ledger_v0.86.json');b=load('ledger_v0.85.json')
    assert a['source_baseline_sha256']!=digest('ledger_v0.85.json')
    return items,dict(parent_hash_claim_86=a['source_baseline_sha256'],actual_85=digest('ledger_v0.85.json'),
           parent_hash_claim_85=b['source_baseline_sha256'],header_revision_86=a['scientific_revision'],
           header_revision_85=b['scientific_revision'],link='OPEN',comparison_six_columns=changed)

def treatments(items):
    byid={}
    for line in read('rules.tsv').splitlines():
        span,kind,source,text=line.split('\t')
        for seg in span.split():
            start,*end=seg.split('-');end=end[0] if end else start
            assert end[0]==start[0]
            for i in range(int(start[1:]),int(end[1:])+1):
                k=start[0]+str(i).zfill(2)
                assert k not in byid,k
                byid[k]=dict(treatment=kind,evidence=source,ruling=text)
    assert byid.keys()==items.keys(),set(items)^set(byid)
    return byid

def algebra():
    # Direct positive-definiteness and explicit separating example, with no float.
    k=s.Symbol('k');a=s.Rational(3,2);b=s.Rational(11,4)
    checks=[]
    for h in [1,2]:
        A=a*s.eye(3)+k*s.diag(-2,1,1)/(3*h)
        low=-3*h*3; high=3*h*3
        assert A.subs(k,s.Rational(low,2)).det()==0 and A.subs(k,s.Rational(high,2*2)).det()==0
        assert A.subs(k,0).is_positive_definite and A.trace()==3*a
        assert (b*A[1,1]-b*A[0,0]-b*k/h).expand()==0
        assert (A.subs(k,3).is_positive_definite)==(h==2)
        checks.append(dict(h=[1,h],lower=[low,2],upper=[high,2*2],
                           at_three_scaled_by_6h=list(A.subs(k,3).diagonal()*6*h)))
    # Ordered and paired terms.
    w=s.symbols('w:3')
    assert s.expand(sum((3*x-sum(w))**2 for x in w)-3*sum((x-y)**2 for x,y in comb(w,2)))==0
    # Euler obstruction and explicit shortest closed covering walk.
    edges=set(comb(range(4),2))
    walk=(0,1,2,3,1,0,2,3,0)
    assert walk[0]==walk[-1] and {tuple(sorted(e)) for e in zip(walk,walk[1:])}==edges
    assert all(sum(i in e for e in edges)%2==1 for i in range(4))
    # Legacy July operator with independently assumed stationary vector.
    J=s.ones(7)*3
    J[:4,:4]=s.ones(4)+8*s.eye(4);J[4:,4:]=9*s.eye(3)
    assert len(J.todok())==43 and J.rank()==6 and J*s.ones(7,1)==21*s.ones(7,1)
    v=s.Matrix([3]*4+[4]*3);r=v.dot(v)
    alt=21*v*v.T+r*(J-3*s.ones(7))
    assert len(alt.todok())==49 and min(alt)>=0
    assert (r*J).charpoly().all_coeffs()==alt.charpoly().all_coeffs()
    # Cubic direction-shell hypothesis. Verify both tensor and unequal fourth moments.
    vec=[s.Matrix(v) for v in product((-1,0,1),repeat=3) if sum(x*x for x in v) in [1,2]]
    assert len(vec)==18 and sum((v*v.T for v in vec),s.zeros(3))==10*s.eye(3)
    assert sum(v[0]**4 for v in vec)==10 and sum(v[0]**2*v[1]**2 for v in vec)==4
    # Endpoint, signed character, and fourth-order expansion checks.
    z=s.Symbol('z')
    assert s.series(-s.log(s.cos(z)),z,0,6).removeO()==z*z/2+z**4/12
    assert (2*s.sqrt(1+s.Rational(1,2)**2))**2==5
    # A discrete bin count is possible only on integer populations.
    assert all((k*72)%75!=0 for k in range(1,25)) and (25*72)%75==0
    return dict(contrast=checks,cover_walk=walk,support_counts=[len(J.todok()),len(alt.todok())],
                shell_axial=sum(v.dot(v)==1 for v in vec),shell_diagonal=sum(v.dot(v)==2 for v in vec))

def raw(book,items):
    rows={}
    def add(k,expr,n,d,check=None):
        assert k in items and k not in rows and type(n)==int and type(d)==int and d
        token=items[k]['exact_form'] if check is None else check
        assert re.fullmatch(r'-?\d+(/\d+)?',token)
        x,*tail=token.split('/');x=int(x);y=int(tail[0]) if tail else 1
        assert y and n*y==d*x,(k,n,d,x,y)
        rows[k]=dict(expression=expr,raw=[n,d],historical_comparator=token,integer_cross_products=[n*y,d*x])
    n=factorial(4)*2**3; delta=2**3-1
    add('C01','(2^3−1)/(4!·2^3)',delta,n)
    add('C02','(4!·2^3−(2^3−1))/(4!·2^3)',n-delta,n)
    add('C03','(2^3−1)/((4!·2^3)·4)',delta,n*4)
    add('C06','(2^3−1)/((4!·2^3)·(3+3−1))',delta,n*(3+3-1))
    add('C07','(6·(2^3−1)+1)/(2^3−1)',6*delta+1,delta)
    add('C08','((2·2^3+1)·6−1)/6',(2*2**3+1)*6-1,6)
    add('C09','(2^3−1)/2^3',delta,2**3)
    add('F04','(3²+3)/4²',3**2+3,4**2)
    a=book['response']['star']
    for k,formula,key in [('Q02','((-2)²+1²+1²)/3²','Q02'),
              ('Q04','(4²+2·4)/4²','child_phase'),('Q05','(3·4−1)/4','child_burden'),
              ('Q10','((−4)²+(−1)²+5²)/(3·9)²','Q10'),('Q11','(24·11)/(16·4)','omega2'),
              ('Q12','(11·16)/(4·24)','response2'),('Q16','((−4)²+(−1)²+5²)/((3·9)²·5)','Q16')]:
        add(k,formula,*a[key])
    add('Q08','(0+1+3)/(3·9)',0+1+3,3*9)
    add('Q27','24/(16·2)',24,16*2)
    add('Q28','(2+8)/2',2+8,2)
    t=book['cell600']
    add('Q37','(720+192)/1200',*t['compatible'])
    add('Q38','288/1200',*t['defects'])
    add('Q39','(144+288)·(2−0)/2',sum(t['by_defects'][::2])*2,2)
    add('Q40','(144+288)/720',*t['corrected_nontrivial'])
    add('Q41','(720−(144+288))/720',t['rings']-t['corrected_nontrivial'][0],t['rings'])
    add('Q43','(3−0)/(1−0)',3-0,1-0)
    add('Q44','(3−1)/(1−0)',3-1,1-0)
    add('Q57','(144+288)/720 split records',*t['corrected_nontrivial'])
    add('Q59','(720·0)/(720·2)',720*0,720*2)
    add('Q60','(288·2+432·0)/(720·2)',2*t['corrected_trivial'][0],t['rings']*2)
    b=book['response']['edge']
    add('Q108','(4·9)/(3·8)',4*9,3*8,'3/2')
    add('Q114','(2·120)/288',b['orbit_sum_each'][1],b['orbit_sum_each'][0])
    add('Q118','(2·8)/(10·6·8)',*b['q_E'],'1/30')
    add('Q119','(6+2)/6',*b['gamma_E'])
    add('Q120','(8·64)/(6·264)',*b['mobility_if_stiffness_is_star'],'32/99')
    add('Q125','6/(6+2)',6,6+2)
    add('Q128','6/(6+2) under γ=μk',6,6+2)
    add('Q129','(264·(2·120))/(64·288)',264*2*120,64*288,'55/16')
    add('Q131','(2·8)/(10·6) on either block',*b['jumps'],'4/15')
    add('Q149','(2·120)/288 event scale only',2*120,288)
    for k,m in rows.items():assert m['historical_comparator'] in items[k]['exact_form']
    return rows

def assemble(book,folder):
    items,diff=recover()
    treatment=treatments(items); old=load('ancestry.json')
    assert len(old)==70 and old.keys()<=items.keys()
    book['arithmetic']=algebra()
    rows=raw(book,items)
    out=[]
    for k,r in items.items():
        ev=old.get(k,{})
        line=dict(**r,**treatment[k],historical_origin=ev.get('Origin',''),historical_dependencies=ev.get('Depends on',''),
             changed_fields=' '.join(diff['comparison_six_columns']['86'].get(k,{})),raw_expression=rows.get(k,{}).get('expression',''),
             verified_pair='/'.join(map(str,rows[k]['raw'])) if k in rows else '')
        out.append(line)
    with (folder/'audit.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(out)
    book['ledger']=dict(items=len(items),detailed_earlier_receipts=len(old),raw_comparisons=len(rows),
                       treatment_counts=dict(Counter(i['treatment'] for i in out)))
    return rows,diff
