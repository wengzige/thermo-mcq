# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Chemical thermodynamics: deterministic scalar helpers, SI by default.
These functions evaluate supplied parameters, not a property database or simulator.
Use `python calc.py --self-test` or `python calc.py --request request.json`.
See CONTRACT.md for arguments, conventions, domain restrictions and status.
"""
import math, json, sys, numbers, inspect, functools
R=8.31446261815324

def finite(*xs):
    if any(isinstance(x,bool) or not isinstance(x,numbers.Real) or not math.isfinite(x) for x in xs):
        raise ValueError('finite real values required; no NaN, infinity, booleans or strings')
def positive(*xs):
    finite(*xs)
    if any(x<=0 for x in xs): raise ValueError('positive finite values required')
def composition(xs):
    xs=list(xs); finite(*xs)
    if not xs or any(x<0 for x in xs) or abs(math.fsum(xs)-1)>1e-10: raise ValueError('mole fractions must be nonnegative and sum to one (1e-10); do not silently normalize')
    return xs

def same_length(*seqs):
    if not seqs or not len(seqs[0]) or any(len(x)!=len(seqs[0]) for x in seqs): raise ValueError('nonempty sequences of equal length required')

def virial_p(T,p,B):
    positive(T,p); finite(B); Z=1+B*p/(R*T); positive(Z); V=Z*R*T/p; positive(V)
    return {'Z':Z,'V_m3_mol':V,'note':'truncated pressure-form virial; applicability must be justified externally'}
def virial_density(T,p,B,C=0.):
    import numpy as np
    positive(T,p); finite(B,C); b=B*p/(R*T); c=C*(p/(R*T))**2
    finite(b,c); coeff=[1,-1,-b,-c]; roots=sorted(float(r.real) for r in np.roots(coeff) if abs(r.imag)<=1e-9*max(1,abs(r.real)) and r.real>0)
    if not roots: raise ValueError('no positive real root')
    z=roots[-1]; v=z*R*T/p; residual=z-1-B/v-C/v**2
    if abs(residual)>1e-8*max(1,abs(z)): raise ValueError('virial root residual too large')
    return {'Z':z,'V_m3_mol':v,'Z_candidates':roots,'residual':residual,'note':'largest gas candidate, verify dilute limit and applicability; no liquid prediction'}
def _params(T,Tc,pc,omega,model):
    positive(T,Tc,pc); tr=T/Tc
    if model=='RKS': model='SRK'
    if model=='RK':
        if omega is not None: finite(omega)
        a=.42748*R**2*Tc**2.5/pc/math.sqrt(T); b=.08664*R*Tc/pc
    elif model in ('SRK','PR'):
        if omega is None: raise ValueError('SRK/PR requires explicit acentric factor omega; zero is not a default')
        finite(omega)
        m=.480+1.574*omega-.176*omega**2 if model=='SRK' else .3746+1.54226*omega-.26992*omega**2
        alpha=(1+m*(1-math.sqrt(tr)))**2
        a=(.42748 if model=='SRK' else .45724)*R**2*Tc**2/pc*alpha
        b=(.08664 if model=='SRK' else .07780)*R*Tc/pc
    else: raise ValueError('model must be RK, SRK/RKS, PR')
    finite(a,b)
    if a<0 or b<=0: raise ValueError('invalid EOS parameters')
    return a,b,model

def _pressure(T,V,a,b,model):
    positive(T,V,b); finite(a)
    if V<=b: raise ValueError('molar volume must exceed covolume b')
    denom=V*(V+b) if model!='PR' else V*V+2*b*V-b*b
    return R*T/(V-b)-a/denom

def cubic_pressure(T,V,Tc,pc,omega=None,model='PR'):
    a,b,model=_params(T,Tc,pc,omega,model); p=_pressure(T,V,a,b,model)
    finite(p)
    return {'p_Pa':p,'a_T':a,'b_m3_mol':b,'model':model,'note':'algebraic pressure; negative or unstable states are not equilibrium states'}

def cubic(T,p,Tc,pc,omega=None,model='PR'):
    import numpy as np
    positive(T,p,Tc,pc); a,b,model=_params(T,Tc,pc,omega,model)
    A=a*p/(R*T)**2; B=b*p/(R*T); finite(A,B)
    co=[1,B-1,A-2*B-3*B*B,-(A*B-B*B-B**3)] if model=='PR' else [1,-1,A-B-B*B,-A*B]
    roots=sorted(float(z.real) for z in np.roots(co) if abs(z.imag)<1e-8*max(1,abs(z.real)) and z.real>B)
    if not roots: raise ValueError('no physical root')
    vs=[z*R*T/p for z in roots]; residuals=[abs(_pressure(T,v,a,b,model)-p)/p for v in vs]
    if not all(math.isfinite(e) and e<=1e-6 for e in residuals): raise ValueError('EOS roots fail pressure back-substitution; near-critical or ill-conditioned case')
    # Pure-component fugacity is model-specific; root candidates not a stability proof.
    lnphis=[]
    for z in roots:
        if model=='PR':
            q=math.sqrt(2); val=z-1-math.log(z-B)-A/(2*q*B)*math.log1p(2*q*B/(z+(1-q)*B))
        else: val=z-1-math.log(z-B)-A/B*math.log1p(B/z)
        finite(val); lnphis.append(val)
    return {'Z_candidates':roots,'V_m3_mol_candidates':vs,'ln_phi_candidates':lnphis,'max_polynomial_residual':max(abs(float(np.polyval(co,z))) for z in roots),'max_relative_pressure_residual':max(residuals),'model':model,'note':'pure-component EOS candidate roots and fugacities only; compare Gibbs/fugacity and check phase stability independently'}
def corresponding_virial(Tr,pr,omega):
    positive(Tr,pr); finite(omega); br=.083-.422/Tr**1.6+omega*(.139-.172/Tr**4.2); z=1+br*pr/Tr; positive(z); return {'B_reduced':br,'Z':z}
def mixture_virial(z,B):
    z=composition(z); n=len(z)
    if len(B)!=n or any(len(r)!=n for r in B): raise ValueError('square B matrix required')
    finite(*(v for row in B for v in row))
    if any(not math.isclose(B[i][j],B[j][i],rel_tol=1e-10,abs_tol=1e-18) for i in range(n) for j in range(n)): raise ValueError('symmetric B matrix required')
    out=math.fsum(z[i]*z[j]*B[i][j] for i in range(n) for j in range(n)); finite(out); return out
def ideal_changes(T1,T2,p1,p2,Cp):
    positive(T1,T2,p1,p2,Cp); return {'delta_H_J_mol':Cp*(T2-T1),'delta_S_J_mol_K':Cp*math.log(T2/T1)-R*math.log(p2/p1)}
def quality(M,Ml,Mv):
    finite(M,Ml,Mv)
    if Mv==Ml: raise ValueError('identical saturated properties')
    q=(M-Ml)/(Mv-Ml)
    if not 0<=q<=1: raise ValueError('not a two-phase quality')
    return q
def steady_energy(mdot,h1,h2,Qdot=0):
    positive(mdot); finite(h1,h2,Qdot); return mdot*(h2-h1)-Qdot
def exergy(deltaH,deltaS,T0,Q):
    """Single heat interaction with the ambient at T0; steady flow, neglect KE/PE.
    Use a common extensive, mass or molar basis for every input. Not multi-reservoir.
    """
    positive(T0); finite(deltaH,deltaS,Q); wac=deltaH-Q; wid=deltaH-T0*deltaS; wl=T0*deltaS-Q
    finite(wac,wid,wl)
    tol=1e-12*max(abs(T0*deltaS),abs(Q),1e-300)
    if wl< -tol: raise ValueError('negative lost work; review boundary/data')
    wl=max(0.,wl)
    eta=wac/wid if wac<0 and wid<0 else wid/wac if wac>0 and wid>0 else None
    if eta is not None and not 0<=eta<=1+1e-12: raise ValueError('invalid thermodynamic efficiency')
    return {'Wac':wac,'Wid':wid,'WL':wl,'eta':eta,'Sgen':wl/T0,'note':'ambient-only heat interaction; same-sign nonzero works required for eta'}
def isentropic_T(T1,pr,k):
    positive(T1,pr,k)
    if k<=1: raise ValueError('k must exceed 1')
    t=T1*pr**((k-1)/k); positive(t); return t
def rankine(h1,h2,h3,h4):
    finite(h1,h2,h3,h4); q=h3-h2; wp=h2-h1; wt=h3-h4; qo=h4-h1; w=wt-wp
    positive(q,wt,qo,w)
    if wp<0 or not 0<w/q<1: raise ValueError('inconsistent Rankine state order or efficiency')
    return {'eta':w/q,'net_work':w,'heat_in':q,'heat_out':qo,'pump_work':wp,'turbine_work':wt,'residual':q-qo-w}
def refrigeration(h1,h2,h3,h4):
    finite(h1,h2,h3,h4)
    if abs(h3-h4)>1e-9*max(abs(h2-h1),abs(h1-h4),abs(h2-h3),1e-300): raise ValueError('ideal throttle requires h3=h4 on consistent basis')
    ql=h1-h4; w=h2-h1; qh=h2-h3; positive(ql,w,qh); return {'COP_R':ql/w,'COP_HP':qh/w,'qL':ql,'qH':qh,'w':w,'residual':qh-ql-w}
def partial_binary(x,M,dMdx):
    finite(x,M,dMdx)
    if not 0<=x<=1: raise ValueError('composition out of range')
    return M+(1-x)*dMdx,M-x*dMdx
def margules(x,A):
    finite(x,A)
    if not 0<=x<=1: raise ValueError('composition out of range')
    return math.exp(A*(1-x)**2),math.exp(A*x*x)
def raoult_bubble(x,psat):
    x=composition(x); same_length(x,psat); positive(*psat)
    p=math.fsum(a*b for a,b in zip(x,psat)); positive(p); return p,[a*b/p for a,b in zip(x,psat)]
def raoult_dew(y,psat):
    y=composition(y); same_length(y,psat); positive(*psat)
    p=1/math.fsum(a/b for a,b in zip(y,psat)); positive(p); return p,[a*p/b for a,b in zip(y,psat)]
def flash(z,K,tol=1e-12):
    z=composition(z); same_length(z,K); positive(*K,tol)
    if tol>1e-8 or tol<1e-15: raise ValueError('tol must be in [1e-15,1e-8]')
    active=[(zi,k) for zi,k in zip(z,K) if zi>0]
    if all(k==1 for zi,k in active): return {'phase':'indeterminate','beta':None,'note':'all present components K=1; energy or another specification needed'}
    if all(abs(k-1)<=tol for zi,k in active): return {'phase':'near_degenerate','beta':None,'note':'all present K approximately one; phase fraction ill-conditioned; obtain more accurate K/stability analysis'}
    def f(b):
        return math.fsum(zi*(k-1)/((1-b)+b*k) for zi,k in active)
    f0,f1=f(0.),f(1.); finite(f0,f1)
    # Only use sign for single-phase decision, explicitly report borderline cases.
    if abs(f0)<=tol: return {'phase':'bubble_candidate','beta':0.,'x':z,'y':[zi*k for zi,k in zip(z,K)],'RR_residual':f0,'note':'borderline; verify incipient composition and model'}
    if abs(f1)<=tol: return {'phase':'dew_candidate','beta':1.,'x':[zi/k for zi,k in zip(z,K)],'y':z,'RR_residual':f1,'note':'borderline; verify incipient composition and model'}
    if f0<0: return {'phase':'liquid_candidate','beta':0.,'x':z,'y':None,'F0':f0,'F1':f1}
    if f1>0: return {'phase':'vapor_candidate','beta':1.,'x':None,'y':z,'F0':f0,'F1':f1}
    a,b=0.,1.
    for _ in range(160):
        m=(a+b)/2; fm=f(m)
        if abs(fm)<=tol and b-a<=max(tol,4e-15): break
        if fm>0:a=m
        else:b=m
        if m==0. or m==1. or a==b:break
    den=[(1-m)+m*k for k in K]; x=[zi/d for zi,d in zip(z,den)]; y=[k*xi for k,xi in zip(K,x)]
    nr=max(abs(math.fsum(x)-1),abs(math.fsum(y)-1)); mr=max(abs(zi-(1-m)*xi-m*yi) for zi,xi,yi in zip(z,x,y))
    if not 0<m<1 or abs(fm)>max(1e-10,10*tol) or nr>1e-9 or mr>1e-10: raise ValueError('flash not numerically certified; residual/normalization/phase failed')
    return {'phase':'two_phase_candidate','beta':m,'x':x,'y':y,'RR_residual':fm,'material_residual':mr,'normalization_residual':nr,'note':'given K algebra only; not full thermodynamic stability'}
def reaction_sum(nu,values):
    same_length(nu,values); finite(*nu,*values); return math.fsum(a*b for a,b in zip(nu,values))
def lnK(deltaG_J_mol,T):
    positive(T); finite(deltaG_J_mol); return -deltaG_J_mol/(R*T)
def vant_hoff(lnK1,dH_J_mol,T1,T2):
    positive(T1,T2); finite(lnK1,dH_J_mol);return lnK1+dH_J_mol/R*(1/T1-1/T2)
def reaction_ideal_gas(n0,nu,K,T,p,pstd=100000):
    positive(K,T,p,pstd); same_length(n0,nu); finite(*n0,*nu)
    if any(n<0 for n in n0) or not any(v<0 for v in nu) or not any(v>0 for v in nu): raise ValueError('invalid reaction; include reactants and products')
    lo=max(-n/v for n,v in zip(n0,nu) if v>0); hi=min(-n/v for n,v in zip(n0,nu) if v<0)
    if hi<=lo: raise ValueError('no feasible interior')
    logp=math.log(p)-math.log(pstd); logk=math.log(K)
    def amounts(x): return [n+v*x for n,v in zip(n0,nu)]
    def fn(x):
        ns=amounts(x); total=math.fsum(ns)
        if total<=0 or any(n<=0 for n,v in zip(ns,nu) if v): raise ValueError('extent too close to boundary for reliable logs')
        return math.fsum(v*(math.log(n)-math.log(total)+logp) for n,v in zip(ns,nu) if v)-logk
    width=hi-lo; a=lo+width*1e-14; b=hi-width*1e-14
    fa,fb=fn(a),fn(b)
    if not fa<=0<=fb: raise ValueError('root not bracketed at representable interior; review phases or extreme K')
    for _ in range(200):
        m=(a+b)/2; f=fn(m)
        if abs(f)<1e-10:break
        if m==a or m==b:break
        if f>0:b=m
        else:a=m
    ns=amounts(m); total=math.fsum(ns); ys=[n/total for n in ns]
    if any(n<0 for n in ns) or abs(f)>1e-8 or abs(math.fsum(ys)-1)>1e-10: raise ValueError('reaction equilibrium not numerically certified')
    return {'extent_mol':m,'n_mol':ns,'y':ys,'lnQ_minus_lnK':f,'pstd_Pa':pstd,'note':'single ideal-gas reaction; user must verify elemental balance and gas-phase stability; K given at T'}
def joback(SB,ST,SP,SV,nA):
    finite(SB,ST,SP,SV,nA)
    if nA<=0 or int(nA)!=nA: raise ValueError('nA must be positive integral atom count')
    tb=198+SB; den=.584+.965*ST-ST*ST; d=.113+.0032*nA-SP; positive(tb,den,d,40+SV); tc=tb/den
    if tc<=tb: raise ValueError('estimated critical temperature must exceed normal boiling point; review group data/model')
    return {'Tb_K':tb,'Tc_K':tc,'pc_MPa':.1/d**2,'Vc_cm3_mol':40+SV}
def linde(h1,h2,h0,loss=0):
    finite(h1,h2,h0,loss); positive(h1-h0)
    if loss<0: raise ValueError('negative loss')
    q=h1-h2-loss; x=q/(h1-h0)
    if not 0<=x<=1: raise ValueError('not a feasible liquid fraction')
    return {'x':x,'q0':q}
def claude(h1,h2,h3,h4,h9,M,loss=0):
    finite(h1,h2,h3,h4,h9,M,loss); positive(h1-h9)
    if not 0<=M<=1 or loss<0 or h3<h4: raise ValueError('invalid split, losses or expander enthalpy drop')
    q=h1-h2+(1-M)*(h3-h4)-loss; x=q/(h1-h9)
    if not 0<=x<=M: raise ValueError('liquid production cannot exceed throttled branch fraction')
    return {'x':x,'q0':q,'throttle_fraction':M}
def adsorption(cw,cs,foc):
    positive(cw,foc); finite(cs)
    if cs<0 or foc>1: raise ValueError('invalid concentration or mass fraction')
    kd=cs/cw; return {'Kd_L_kg':kd,'Koc_L_kg':kd/foc}
def henry_pc(Kaw,T):
    positive(T); finite(Kaw)
    if Kaw<0: raise ValueError('negative partition coefficient')
    return Kaw*R*T

# Certify finite outputs even for direct Python calls, not only JSON CLI.
def _certified(fn):
    @functools.wraps(fn)
    def wrapped(*args, **kwargs):
        result=fn(*args,**kwargs)
        json.dumps(result,allow_nan=False)
        return result
    return wrapped
for _name in ('virial_p','virial_density','cubic','cubic_pressure','corresponding_virial','mixture_virial','ideal_changes','quality','steady_energy','exergy','isentropic_T','rankine','refrigeration','partial_binary','margules','raoult_bubble','raoult_dew','flash','reaction_sum','lnK','vant_hoff','reaction_ideal_gas','joback','linde','claude','adsorption','henry_pc'):
    globals()[_name]=_certified(globals()[_name])

# Explicit, allowlisted JSON interface; no arbitrary code or dynamic evaluation.
OPERATIONS={f.__name__:f for f in (virial_p,virial_density,cubic,cubic_pressure,corresponding_virial,mixture_virial,ideal_changes,quality,steady_energy,exergy,isentropic_T,rankine,refrigeration,partial_binary,margules,raoult_bubble,raoult_dew,flash,reaction_sum,lnK,vant_hoff,reaction_ideal_gas,joback,linde,claude,adsorption,henry_pc)}
def dispatch(request):
    if not isinstance(request,dict) or set(request)!={'operation','inputs','basis_confirmed','applicability_confirmed'}: raise ValueError('request keys must be operation, inputs, basis_confirmed, applicability_confirmed')
    if request['basis_confirmed'] is not True or request['applicability_confirmed'] is not True: raise ValueError('caller must verify units/basis and physical model applicability first')
    name=request['operation']; args=request['inputs']
    if not isinstance(name,str) or name not in OPERATIONS or not isinstance(args,dict): raise ValueError('unknown operation or invalid inputs')
    fn=OPERATIONS[name]; inspect.signature(fn).bind(**args)
    result=fn(**args)
    # Raises on any non-finite nested value; JSON cannot silently publish NaN.
    json.dumps(result,allow_nan=False)
    return {'status':'computed_candidate','operation':name,'result':result,'units_and_applicability':'caller confirmed; not independently established by script'}

def selftest():
    checks=[]
    def near(name,got,want,tol):
        checks.append({'case':name,'actual':got,'expected':want,'abs_tol':tol,'pass':abs(got-want)<=tol})
    def raises(name,fn):
        try:fn(); good=False
        except ValueError:good=True
        checks.append({'case':name,'pass':good,'expected':'ValueError'})
    near('book 2-1 virial Z',virial_p(473.15,1.013e6,-388e-6)['Z'],.9000,.0002)
    near('book 2-1 virial volume cm3/mol',virial_p(473.15,1.013e6,-388e-6)['V_m3_mol']*1e6,3495,2)
    near('book 2-2 RK vapor root',cubic(473,1e6,508.3,4.764e6,model='RK')['V_m3_mol_candidates'][-1],.003563,3e-6)
    near('PR polynomial residual',cubic(300,1e5,190.56,4.599e6,.011)['max_polynomial_residual'],0,1e-10)
    near('corresponding state Z',corresponding_virial(1,.1,.1)['Z'],.96577,1e-5)
    near('binary virial',mixture_virial([.5,.5],[[-100,-150],[-150,-200]]),-150,1e-12)
    near('ideal delta H',ideal_changes(300,400,1e5,2e5,30)['delta_H_J_mol'],3000,1e-9)
    near('ideal delta S',ideal_changes(300,400,1e5,2e5,30)['delta_S_J_mol_K'],2.8675,.02)
    near('quality',quality(1500,500,2500),.5,1e-12)
    near('steady shaft power',steady_energy(1,200,300),100,1e-12)
    x=exergy(-913.9,.2088,293,-7.1)
    near('book 4-1 lost work',x['WL'],68.3,.1); near('book 4-1 efficiency',x['eta'],.93,.001)
    near('ideal isentropic T',isentropic_T(300,2,1.4),365.7,.1)
    near('Rankine efficiency',rankine(200,210,3200,2300)['eta'],890/2990,1e-10)
    near('refrigeration COP',refrigeration(400,450,250,250)['COP_R'],3,1e-12)
    near('heat pump COP',refrigeration(400,450,250,250)['COP_HP'],4,1e-12)
    near('partial molar 1',partial_binary(.25,10.25,2)[0],11.75,1e-12)
    near('partial molar 2',partial_binary(.25,10.25,2)[1],9.75,1e-12)
    near('Margules gamma',margules(.5,1)[0],1.2840254,1e-7)
    near('bubble p',raoult_bubble([.5,.5],[100,50])[0],75,1e-12)
    near('dew p',raoult_dew([.5,.5],[100,50])[0],66.6666667,1e-6)
    f=flash([.5,.5],[2,.5]); near('flash beta',f['beta'],.5,1e-9); near('flash composition',f['x'][0],1/3,1e-9); near('flash material residual',f['material_residual'],0,1e-12)
    near('reaction enthalpy',reaction_sum([-1,1],[-20,-100]),-80,1e-12)
    near('book 8-4 equilibrium constant',math.exp(lnK(reaction_sum([-1,-1,1],[68500,-228400,-166700]),298)),15.55,.07)
    near('8-5 independent formula recomputation (printed answer discrepant)',math.exp(vant_hoff(math.log(15.55),-44710,298,373)),.4130163,1e-6)
    near('ideal A to B equilibrium extent',reaction_ideal_gas([1,0],[-1,1],3,300,1e5)['extent_mol'],.75,1e-9)
    near('Kaw Henry',.2*R*298.15,495.8,.1)
    near('Joback Tc',joback(100,.1,.005,100,10)['Tc_K'],444.444,.001)
    near('Joback pc',joback(100,.1,.005,100,10)['pc_MPa'],5.10204,1e-5)
    near('Linde liquid fraction',linde(300,250,100)['x'],.25,1e-12)
    near('adsorption Koc',adsorption(.01,.02,.05)['Koc_L_kg'],40,1e-12)
    raises('invalid composition',lambda:flash([.6,.6],[2,.5])); raises('negative K',lambda:flash([.5,.5],[2,-.5])); raises('invalid quality',lambda:quality(3000,500,2500)); raises('negative lost work',lambda:exergy(100,-1,300,0)); raises('not isenthalpic throttle',lambda:refrigeration(400,450,250,260)); raises('invalid adsorption fraction',lambda:adsorption(.01,.02,0)); raises('invalid Linde yield',lambda:linde(250,300,100));
    checks.append({'case':'all K unity','expected':'indeterminate','actual':flash([.5,.5],[1,1])['phase'],'pass':flash([.5,.5],[1,1])['phase']=='indeterminate'})
    print(json.dumps({'passed':sum(c['pass'] for c in checks),'total':len(checks),'checks':checks},ensure_ascii=False,indent=2)); return 0 if all(c['pass'] for c in checks) else 1

if __name__=='__main__':
    if sys.argv[1:]==['--self-test']: sys.exit(selftest())
    if len(sys.argv)==3 and sys.argv[1]=='--request':
        try:
            with open(sys.argv[2],encoding='utf-8') as f: req=json.load(f,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('nonfinite JSON constant')))
            print(json.dumps(dispatch(req),ensure_ascii=False,allow_nan=False,indent=2)); sys.exit(0)
        except (ValueError,TypeError,ArithmeticError,ImportError,OSError) as exc:
            print(json.dumps({'status':'rejected','reason':str(exc)},ensure_ascii=False)); sys.exit(2)
    print(__doc__); sys.exit(2)
