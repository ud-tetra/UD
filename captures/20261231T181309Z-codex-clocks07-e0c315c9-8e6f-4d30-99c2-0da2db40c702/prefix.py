"""Post-panel display for the two examples only. Each cut uses its own matrix test."""
from pathlib import Path
import json
import numpy as np
import timing
def main():
    T=json.loads(Path(__file__).with_name('timing.json').read_text())
    box=np.stack([timing.rows(g) for g in timing.GRAPHS])
    result=[]
    for case in T['outcomes']['256']['examples']:
        full=case['reports']
        g=case['graph']
        assert full==[list(e) for e in timing.report(box[timing.GRAPHS.index(g)],(3,3,1,-1),256)]
        lengths=[];counts=[];masks=[]
        for k in range(49):
            ev=[e for e in full if e[0]<k*64]
            rest=timing.decode(box,ev,256)
            assert g in rest
            lengths.append(len(ev));counts.append(len(rest));masks.append(timing.code(rest))
        assert rest==case['remaining']==[g]
        first=counts.index(1)
        assert (first,lengths[first])=={41:(19,11),45:(18,10)}[g]
        result.append(dict(graph=g,cut_step="1/4",report_counts=lengths,survivor_counts=counts,survivors_hex=masks))
    return result
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable checks')
    print(json.dumps(main(),separators=(',',':')))
