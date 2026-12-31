"""Run the exact replay in a temporary directory. Python 3.12, SymPy 1.14."""
from pathlib import Path
import csv,hashlib,json,shutil,sys,tempfile
sys.dont_write_bytecode=True
import sympy as s
import audit,overlap,spectra,retained,transfer,sample
here=Path(__file__).resolve().parent

def fixed(x):
    if isinstance(x,s.Integer):return int(x)
    raise TypeError('Not an integer output '+repr(x))

def encode(p,u):
    p.write_text(json.dumps(u,indent=2,ensure_ascii=False,default=fixed)+'\n',encoding='utf-8')

def verify(result):
    # Multiple controls that would still pass value-only tests.
    r=result['transfer']['controls']
    assert r['redistributed']['base_counts']==r['threshold']['base_counts']==[15]*6
    assert r['threshold']['coefficient_b4']==r['redistributed']['coefficient_b4']==[90,48]
    assert r['threshold']['coefficient_b6']==[-2250,1440]
    assert r['redistributed']['coefficient_b6']==[-2256,1440]
    assert r['threshold_with_noncontact']['g_derivatives']==r['threshold']['g_derivatives']
    assert r['below']['closure_defect']>0
    assert r['none']['coefficient_b4']==[0,48]
    assert r['odd']['contacts']==6*40 and r['even']['contacts']==6*75
    sig=result['response']['star']['split']
    assert sum(sig['conditional_squares'][:2])*729==42*sig['conditional_squares'][2]
    assert result['transfer']['circuit']['signed_work_difference_sum_and_whole']==[
        [96,-24,75],[64,-16,50],[-24,96,75],[-16,64,50]]
    assert result['transfer']['circuit']['launch_A']==[72,75]
    assert result['transfer']['circuit']['launch_B']==[48,50]
    assert result['transfer']['circuit']['launch_A']!=result['transfer']['circuit']['launch_B']
    assert 72*50==48*75
    assert sorted(x['threshold'] for x in result['chains']['partitions'])==[60,60,90,90]

def main():
    if not __debug__:raise RuntimeError('Run without Python optimization')
    if sys.argv[1:] not in ([],['--generate']):raise SystemExit('Usage: python replay.py [--generate]')
    new=bool(sys.argv[1:])
    if not new:
        for line in audit.read('SHA256SUMS').splitlines():
            h,n=line.split('  ',1)
            if Path(n).name!=n or h!=audit.digest(n): raise ValueError('Hash mismatch '+n)
    output=dict(edition='0.8',physical_promotion=0,cell600=overlap.check(),chains=spectra.check(),
                response=retained.check(),transfer=transfer.check(),sample=sample.check())
    verify(output)
    with tempfile.TemporaryDirectory() as path:
        tmp=Path(path)
        raw,changes=audit.assemble(output,tmp)
        encode(tmp/'results.json',output)
        encode(tmp/'raw_pairs.json',raw)
        encode(tmp/'changes.json',changes)
        assert len(raw)==38 and len(list(csv.DictReader((tmp/'audit.csv').open(encoding='utf-8'))))==235
        for p in sorted(tmp.iterdir()):
            if new:shutil.copyfile(p,here/p.name)
            elif p.read_bytes()!=(here/p.name).read_bytes():raise ValueError('Output mismatch '+p.name)
    print(json.dumps(output['ledger'],ensure_ascii=False))
    print('PASS   150 coset cases, 30 facet partitions, 4096 masks, 48 integral lifts, 24 character terms')
    print('PASS   signed work, 90-contact construction, equal-count control, spectra, ledger comparisons')
    print('Scope  exact finite objects and conditional models. No experimental data or independent review.')
if __name__=='__main__':main()
