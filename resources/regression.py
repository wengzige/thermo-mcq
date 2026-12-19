# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Reproducible, deterministic checks. scipy is only needed for independent test oracles."""
import json, math, random, sys
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
import calc as c
rng=random.Random(20261209)
checks=[]
def check(name, fn, kind='synthetic'):
    try:
        v=fn(); ok=bool(v); err=None if ok else 'assertion failed'
    except Exception as exc: ok=False; err=f'{type(exc).__name__}: {exc}'
    checks.append(dict(name=name,kind=kind,passed=ok,error=err))
def close(a,b,rtol=1e-8,atol=1e-10):return math.isclose(a,b,rel_tol=rtol,abs_tol=atol)
def reject(fn):
    try: fn()
    except (ValueError,TypeError,ArithmeticError): return True
    return False
# Source examples: textbook numeric checks, distinguish exact formula vs approximated book rounding.
check('example 2-1 density virial: independent Brent root; printed V discrepant',lambda: close(c.virial_density(473.15,1.013e6,-388e-6,-26000e-12)['V_m3_mol'],brentq(lambda v:1.013e6*v/(c.R*473.15)-1+388e-6/v+26000e-12/v**2,.002,.005,xtol=1e-16),rtol=1e-10),'source-discrepancy')
check('example 2-3 RK independent p(V); printed pressure discrepant',lambda:close(c.cubic_pressure(273.15,4.636e-5,126.1,3.394e6,.040,'RK')['p_Pa'],c.R*273.15/(4.636e-5-.08664*c.R*126.1/3.394e6)-(.42748*c.R**2*126.1**2.5/3.394e6)/(math.sqrt(273.15)*4.636e-5*(4.636e-5+.08664*c.R*126.1/3.394e6)),rtol=1e-10),'source-discrepancy')
check('example 2-3 SRK pressure',lambda:close(c.cubic_pressure(273.15,4.636e-5,126.1,3.394e6,.040,'SRK')['p_Pa']/1e6,93.276,rtol=.0003),'textbook')
check('example 9-5 Henry coefficient',lambda:close(2.53e-5/(2.7e-3/352.46),3.3,rtol=.02),'textbook')
check('example 9-5 Kaw',lambda:close((2.53e-5/(2.7e-3/352.46))/(c.R*293),.0014,rtol=.06),'textbook')
check('example 8-5 independent formula, not printed value',lambda:close(math.exp(c.vant_hoff(math.log(15.55),-44710,298,373)),.4130163,rtol=3e-6),'source-discrepancy')
# Targeted adversarial cases.
negative={
'finite inputs but overflow output':lambda:c.steady_energy(1e308,0,1e308),
'NaN virial':lambda:c.virial_p(300,1e5,float('nan')),
'infinite matrix':lambda:c.mixture_virial([.5,.5],[[1,float('inf')],[float('inf'),1]]),
'asymmetric small B matrix':lambda:c.mixture_virial([.5,.5],[[1e-5,1e-12],[1.1e-12,2e-5]]),
'PR missing omega':lambda:c.cubic(300,1e5,190.56,4.599e6),
'SRK missing omega':lambda:c.cubic(300,1e5,190.56,4.599e6,model='SRK'),
'nonfinite omega':lambda:c.cubic(300,1e5,190.56,4.599e6,float('inf')),
'volume below b':lambda:c.cubic_pressure(300,1e-12,190.56,4.599e6,.011),
'negative absolute temperature':lambda:c.ideal_changes(-10,300,1e5,2e5,30),
'nonfinite steady flow':lambda:c.steady_energy(1,float('inf'),10),
'NaN exergy':lambda:c.exergy(100,float('nan'),300,0),
'negative pump work':lambda:c.rankine(200,190,3200,2300),
'negative condenser rejection':lambda:c.rankine(200,210,3200,100),
'nonfinite refrigeration':lambda:c.refrigeration(float('nan'),450,250,250),
'NaN partial molar input':lambda:c.partial_binary(.3,1,float('nan')),
'NaN activity parameter':lambda:c.margules(.4,float('nan')),
'empty composition':lambda:c.raoult_bubble([],[]),
'mismatched length':lambda:c.raoult_dew([.5,.5],[1e5]),
'negative composition':lambda:c.flash([1.1,-.1],[2,.5]),
'nonfinite K':lambda:c.flash([.5,.5],[2,float('inf')]),
'invalid tolerance':lambda:c.flash([.5,.5],[2,.5],.1),
'NaN reaction coefficient':lambda:c.reaction_sum([float('nan'),1],[1,2]),
'empty reaction':lambda:c.reaction_sum([],[]),
'negative standard pressure':lambda:c.reaction_ideal_gas([1,0],[-1,1],1,300,1e5,-1),
'NaN reaction initial mole':lambda:c.reaction_ideal_gas([float('nan'),0],[-1,1],1,300,1e5),
'extreme K beyond numerical resolution':lambda:c.reaction_ideal_gas([1,0],[-1,1],1e300,300,1e5),
'noninteger atom count':lambda:c.joback(100,.1,.005,100,2.3),
'negative cryogenic loss':lambda:c.linde(300,250,100,-1),
'Claude liquid exceeds split':lambda:c.claude(300,100,200,100,0,.1),
'nonfinite adsorption':lambda:c.adsorption(.01,float('nan'),.05),
'negative Henry partition':lambda:c.henry_pc(-1,300),
'boolean numerical input':lambda:c.virial_p(True,1e5,0),
'unknown dispatch operation':lambda:c.dispatch({'operation':'eval','inputs':{},'basis_confirmed':True,'applicability_confirmed':True}),
'unverified applicability':lambda:c.dispatch({'operation':'flash','inputs':{'z':[.5,.5],'K':[2,.5]},'basis_confirmed':True,'applicability_confirmed':False}),
'unknown dispatch arg':lambda:c.dispatch({'operation':'flash','inputs':{'z':[.5,.5],'K':[2,.5],'foo':1},'basis_confirmed':True,'applicability_confirmed':True})}
for name,fn in negative.items():check(name,lambda fn=fn:reject(fn),'negative')
check('bubble boundary',lambda:c.flash([.5,.5],[1.5,.5])['phase']=='bubble_candidate','edge')
check('dew boundary',lambda:c.flash([.5,.5],[2,2/3])['phase']=='dew_candidate','edge')
check('all K equal 1 with absent component',lambda:c.flash([1,0],[1,1e-200])['phase']=='indeterminate','edge')
check('all K approximately one',lambda:c.flash([.5,.5],[1+1e-13,1-1e-13])['phase']=='near_degenerate','edge')
check('extreme finite K; no cancellation at beta=1',lambda:close(c.flash([.5,.5],[1e20,1e-20])['beta'],.5),'edge')
check('zero mole component',lambda:close(c.flash([.5,.5,0],[2,.5,1e-200])['beta'],.5),'edge')
check('Claude physical yield and Linde limit',lambda:close(c.claude(300,250,200,150,100,1)['x'],c.linde(300,250,100)['x']),'edge')
check('zero work efficiency undefined',lambda:c.exergy(0,0,300,0)['eta'] is None,'edge')
check('RKS alias',lambda:c.cubic(300,1e5,190.56,4.599e6,.011,'SRK')==c.cubic(300,1e5,190.56,4.599e6,.011,'RKS'),'edge')
check('SI request contract',lambda:c.dispatch({'operation':'virial_p','inputs':{'T':300,'p':1e5,'B':0},'basis_confirmed':True,'applicability_confirmed':True})['status']=='computed_candidate','edge')
# Randomized, reproducible checks against independent formula or solver.
for i in range(100):
    n=rng.randrange(2,7); z=np.array([rng.random()+.01 for _ in range(n)]); z=(z/z.sum()).tolist(); K=[10**rng.uniform(-3,3) for _ in z]
    def compare(z=z,K=K):
        f=lambda b:sum(zi*(ki-1)/((1-b)+b*ki) for zi,ki in zip(z,K)); g=c.flash(z,K)
        if f(0)<0: return g['phase']=='liquid_candidate'
        if f(1)>0: return g['phase']=='vapor_candidate'
        expected=brentq(f,0,1,xtol=1e-14)
        return close(g['beta'],expected,rtol=1e-9,atol=2e-11) and g['normalization_residual']<1e-9 and g['material_residual']<1e-10 and abs(g['RR_residual'])<1e-10
    check(f'flash independent Brent root {i:03}',compare,'random-solver')
for i in range(60):
    T=rng.uniform(200,900); p=10**rng.uniform(3,7); model=['RK','SRK','PR'][i%3]; tc=190.56; pc=4.599e6; w=.011
    def compare(T=T,p=p,model=model,tc=tc,pc=pc,w=w):
        v=c.cubic(T,p,tc,pc,w,model)['V_m3_mol_candidates'][-1]
        # Independent implementation of physical p(V), no reuse of the root polynomial.
        R=c.R; tr=T/tc
        b=(.07780 if model=='PR' else .08664)*R*tc/pc
        if model=='RK':a=.42748*R**2*tc**2.5/(pc*math.sqrt(T))
        elif model=='SRK':a=.42748*R**2*tc**2/pc*(1+(.480+1.574*w-.176*w*w)*(1-math.sqrt(tr)))**2
        else:a=.45724*R**2*tc**2/pc*(1+(.3746+1.54226*w-.26992*w*w)*(1-math.sqrt(tr)))**2
        f=lambda v:R*T/(v-b)-a/(v*(v+b) if model!='PR' else v*v+2*b*v-b*b)-p
        oracle=brentq(f,b*(1+1e-9),max(10*R*T/p,100*b),xtol=1e-15,rtol=1e-12)
        return close(v,oracle,rtol=2e-8,atol=1e-14) and abs(f(v))/p<1e-7
    check(f'{model} pressure inverse Brent {i:03}',compare,'random-solver')
for i in range(40):
    K=10**rng.uniform(-4,4); p=10**rng.uniform(3,7); initial=rng.uniform(.1,10); inert=rng.uniform(0,10)
    check(f'ideal A to B analytic solution {i:03}',lambda K=K,p=p,initial=initial,inert=inert:close(c.reaction_ideal_gas([initial,0,inert],[-1,1,0],K,300,p)['extent_mol'],initial*K/(1+K),rtol=2e-8,atol=1e-11),'random-analytic')
for i in range(20):
    T=rng.uniform(250,650); p=10**rng.uniform(4,6); model=['RK','SRK','PR'][i%3]
    def phi(T=T,p=p,model=model):
        def integrand(q):
            if q==0:return 0
            return (c.cubic(T,q,190.56,4.599e6,.011,model)['Z_candidates'][-1]-1)/q
        oracle=quad(integrand,0,p,epsabs=1e-10,epsrel=1e-8)[0]
        return close(c.cubic(T,p,190.56,4.599e6,.011,model)['ln_phi_candidates'][-1],oracle,rtol=1e-7,atol=2e-9)
    check(f'{model} fugacity pressure integral {i:03}',phi,'random-integral')
for i in range(30):
    x=rng.random(); cp=rng.uniform(10,100); T1=rng.uniform(200,500); T2=rng.uniform(500,900); p1=10**rng.uniform(3,6);p2=10**rng.uniform(3,6)
    def changes(cp=cp,T1=T1,T2=T2,p1=p1,p2=p2):
        a=c.ideal_changes(T1,T2,p1,p2,cp); b=c.ideal_changes(T2,T1,p2,p1,cp); return close(a['delta_H_J_mol']+b['delta_H_J_mol'],0) and close(a['delta_S_J_mol_K']+b['delta_S_J_mol_K'],0)
    check(f'ideal property path reversal {i:03}',changes,'random-invariant')
from collections import Counter
report={'seed':20261209,'python':sys.version.split()[0],'numpy':np.__version__,'test_scope':'numerical helper tests, not host AI or whole-textbook verification','total':len(checks),'passed':sum(x['passed'] for x in checks),'categories':dict(Counter(x['kind'] for x in checks)),'checks':checks}
print(json.dumps(report,ensure_ascii=False,indent=2));sys.exit(0 if report['passed']==report['total'] else 1)
