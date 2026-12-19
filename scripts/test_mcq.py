#!/usr/bin/env python3
# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Deterministic fixture, schema, permutation, grader and numeric checks.
Does NOT run or assess an LLM. Authored conceptual keys are not independently certified by this script.
"""
import copy,json,math,re,sys
from pathlib import Path
import mcq_eval as e
sys.path.insert(0,str(e.ROOT/'resources'));import calc as c
q=e.load(e.BANK/'questions.json');k=e.load(e.BANK/'keys.json');key=e.validate_bank(q,k)
checks=[]
def check(name,f):
    try: ok=bool(f());error=None if ok else 'false assertion'
    except Exception as ex:ok=False;error=str(ex)
    checks.append({'name':name,'pass':ok,'error':error})
def rejects(f):
    try:f();return False
    except (ValueError,KeyError,TypeError):return True
def near(x,y,tol=1e-8):return math.isclose(x,y,rel_tol=tol,abs_tol=tol)
rule_text=(e.ROOT/'references/exam/concept-discriminators.md').read_text(encoding='utf-8'); rules=set(re.findall(r'^- (C\d\d-\d\d)',rule_text,re.M))
for case in q:
    a=key[case['id']];check(case['id']+' rule and chapter references',lambda a=a,case=case:set(a['rules'])<=rules and set(case['chapters'])=={int(r[1:3]) for r in a['rules']})
check('all 11 chapters represented',lambda:set().union(*(set(x['chapters']) for x in q))==set(range(1,12)))
check('negative stems represented',lambda:sum(x['target']=='false' for x in q)>=4)
check('unknown options represented',lambda:sum(len(x['unresolved']) for x in k)>=2)
check('variable selection count including 1, 2, 3, 4',lambda:{1,2,3,4}<={len(x['selected']) for x in k})
check('extended labels represented',lambda:any(len(x['options'])>4 for x in q))
check('keys contain per-option explanations',lambda:all(set(x['reason'])==set(x['truth']) for x in k))
for seed in [0,1,2,3,17,42,20261209,991]:
    exam,ex=e.make_exam(q,k,seed); orig={x['id']:x for x in q}
    def mapping_ok(exam=exam,ex=ex):
        for x in exam['questions']:
            old=orig[x['id']]; by_text={o['text']:o['label'] for o in old['options']}; truth=key[x['id']]['truth']; target={'true':'TRUE','false':'FALSE'}[old['target']]
            selected={o['label'] for o in x['options'] if truth[by_text[o['text']]]==target}; unresolved={o['label'] for o in x['options'] if truth[by_text[o['text']]]=='UNRESOLVED'}
            if selected!=set(ex[x['id']]['selected']) or unresolved!=set(ex[x['id']]['unresolved']) or x['stem']!=old['stem']:return False
        return True
    check('permutation mapping '+str(seed),mapping_ok)
    pred={'exam_id':exam['exam_id'],'answers':[{'id':i,'selected':a['selected'],'unresolved':a['unresolved']} for i,a in ex.items()]}
    check('perfect fixture score '+str(seed),lambda:e.grade(exam,ex,pred)['exact_with_uncertainty']==len(q))
exam,ex=e.make_exam(q,k,42);pred={'exam_id':exam['exam_id'],'answers':[{'id':i,'selected':a['selected'],'unresolved':a['unresolved']} for i,a in ex.items()]}
first=next(a for a in pred['answers'] if a['selected'] and set(ex[a['id']]['valid_labels'])-set(a['selected'])-set(a['unresolved']))
p=copy.deepcopy(pred);t=next(a for a in p['answers'] if a['id']==first['id']);t['selected'].pop()
check('missed option is exact-set failure',lambda:e.grade(exam,ex,p)['exact_selected']==len(q)-1 and e.grade(exam,ex,p)['missed_selected_count']==1)
p=copy.deepcopy(pred);t=next(a for a in p['answers'] if a['id']==first['id']);t['selected'].append(next(iter(set(ex[t['id']]['valid_labels'])-set(t['selected'])-set(t['unresolved']))))
check('extra option is exact-set failure',lambda:e.grade(exam,ex,p)['exact_selected']==len(q)-1 and e.grade(exam,ex,p)['extra_selected_count']==1)
p=copy.deepcopy(pred);a=next(x for x in p['answers'] if x['unresolved']);a['unresolved']=[]
check('uncertainty omission separate from selected match',lambda:e.grade(exam,ex,p)['exact_selected']==len(q) and e.grade(exam,ex,p)['exact_with_uncertainty']==len(q)-1)
p=copy.deepcopy(pred);p['answers'].pop();check('missing response not counted correct',lambda:e.grade(exam,ex,p)['answered']==len(q)-1 and e.grade(exam,ex,p)['exact_selected']==len(q)-1)
p=copy.deepcopy(pred);p['exam_id']='wrong';check('wrong exam ID rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'].append(p['answers'][0]);check('duplicate question rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'][0]['selected']=['Z'];check('unknown label rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'][0]['selected']=['A','A'];check('duplicate label rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'][0]['selected']=['A'];p['answers'][0]['unresolved']=['A'];check('overlap rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'][0]['id']='M999';check('unknown question rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
p=copy.deepcopy(pred);p['answers'][0]['selected']='AB';check('ambiguous non-array rejected',lambda:rejects(lambda:e.grade(exam,ex,p)))
for ch in range(1,12):
    check('chapter '+str(ch)+' filter',lambda ch=ch: {x['id'] for x in e.make_exam(q,k,42,[ch])[0]['questions']}=={x['id'] for x in q if ch in x['chapters']})
# Numerical assertions referenced by authored MCQs; compare actual calculations and analytic target.
check('M05 virial Z and V sign',lambda:near(c.virial_p(300,100000,-1e-4)['Z'],1-1e-4*100000/(c.R*300)) and abs(c.virial_p(300,100000,-1e-4)['Z']-.9960)<5e-5)
check('M07 mixture virial',lambda:near(c.mixture_virial([.5,.5],[[-100,-200],[-200,-300]]),-200))
check('M09 ideal gas isothermal entropy',lambda:near(c.ideal_changes(300,300,1e5,2e5,30)['delta_H_J_mol'],0) and near(c.ideal_changes(300,300,1e5,2e5,30)['delta_S_J_mol_K'],-c.R*math.log(2)))
check('M12 quality',lambda:near(c.quality(750,200,2400),.25))
check('M15 input work comparison',lambda:near(100-80,20) and near(80/100,.8))
check('M19 Carnot COP',lambda:near(300/(400-300),3) and near(400/(400-300),4))
check('M22 partial molar',lambda:all(near(x,y) for x,y in zip(c.partial_binary(.25,10.25,2),(11.75,9.75))))
check('M24 component fugacity',lambda:near(.4*.8*200,64))
check('M26 Margules',lambda:all(near(math.log(x),.5) for x in c.margules(.5,2)))
check('M28 phase rule arithmetic',lambda:(1-2+2,2-2+2,2-3+2,2-2+2-1)==(1,2,1,1))
check('M30 bubble/dew',lambda:near(c.raoult_bubble([.5,.5],[200,100])[0],150) and near(c.raoult_bubble([.5,.5],[200,100])[1][0],2/3) and near(c.raoult_dew([.5,.5],[200,100])[0],400/3))
check('M32 flash beta, x, y',lambda:(lambda f:near(f['beta'],.5) and near(f['x'][0],1/3) and near(f['y'][0],2/3))(c.flash([.5,.5],[2,.5])))
check('M38 reaction direction',lambda:c.R*300*math.log(.1/10)<0)
check('M42 partition and log',lambda:near(.004/.001,4) and abs(math.log10(4)-.6021)<.0001)
check('M51 reaction combination',lambda:near(math.exp(math.log(2)+2*math.log(3)),18) and near(math.exp(-math.log(2)-2*math.log(3)),1/18))
check('M55 temperature difference',lambda:near((50+273.15)-(30+273.15),20))
result={'scope':'fixture and deterministic validation only; not model accuracy or proof of conceptual key correctness','questions':len(q),'options':sum(len(x['options']) for x in q),'concept_rules':len(rules),'total':len(checks),'passed':sum(x['pass'] for x in checks),'checks':checks}
print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(0 if result['total']==result['passed'] else 1)
