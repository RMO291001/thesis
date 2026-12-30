"""B-007, extra runs after the review, reported only: 60 s after the main short circuit (bus 26) and its suggested second place (bus 25) at all 96 points; shallow dips over 60 s; upper freeze limit 1.2 instead of 1.1 p.u.
Protection only watched (first trip recorded, nothing switched off), step 5 ms. Python model gridv1.py. Diagnosis only: the model is not changed."""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys; sys.path.insert(0,'C:/Users/ribbi/OneDrive/Desktop/Thesis Main/04_Implementation/grid_v1')
import numpy as np, gridv1 as N, run_checks as R
from multiprocessing import Pool
D=lambda j,u,L:dict(kind='dip',plant=j,volt=u,length=L,t=1.0); S=lambda b,l:dict(kind='short',bus=b,line=l,length=.1,t=1.0)
def one(a):
    name,ev,sel,o,T=a; pts=[p for p,_ in R.random_points() if (len(p['off'])>0,p['mode'])==sel]; g=N.Grid([(p,ev) for p in pts],N.options(trip=N.WATCH,**o)); r=g.run(T,.005,out=.1); e=r['ext']; f=np.nanmin(np.where(np.isnan(e['trip']),np.inf,e['trip']),1); V=abs(r['V'][:,-1,10:12]).max(1); w=np.sort(f[(f>3)&np.isfinite(f)]).round(1).tolist()
    return f"{name}; 35 and 36 {'off' if sel[0] else 'on'}, mode {sel[1]}; {o or 'the model'}; {T:.0f} s: first trips before 3 s at {(f<=3).sum()}, later at {len(w)} of {len(pts)} points {w}; out of step {int((~np.isnan(e['sync'])).sum())}; highest average {e['reading'][:,:,1].max():.3f} p.u.; at the end a converter above 1.1 p.u. at {(V>1.1).sum()} points (highest {V.max():.3f})"
if __name__=='__main__':
    four=[(o,m) for o in (False,True) for m in 'QV']; J=[('Short circuit at bus 26, line 26-27 off',S(26,(26,27)),s,{},60) for s in four]+[('Short circuit at bus 25, line 2-25 off',S(25,(2,25)),s,{},60) for s in four]
    J+=[(f'Dip at bus {N.PLANT_BUS[j]} to {u} p.u. for {L} s',D(j,u,L),(True,'V'),o,60) for o in ({},dict(VUP=1.2)) for j,u,L in ((1,.8,.10),(0,.8,.15))]+[(f'Dip at bus {N.PLANT_BUS[j]} to {u} p.u. for {L} s',D(j,u,L),(True,'V'),dict(VUP=1.2),20) for j,u,L in ((1,.8,.15),(1,.7,.15),(1,.5,.15))]
    print(__doc__,'\n')
    with Pool(4) as q:
        for x in q.imap(one,J): print(x,flush=True)
