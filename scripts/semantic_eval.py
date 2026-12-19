#!/usr/bin/env python3
# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Export authored semantic variants and score externally supplied judgments; not a semantic solver."""
import argparse, hashlib, json, random
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; BANK=ROOT/'assets/assessment/semantic'
def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def dump(p,v):
    with open(p,'x',encoding='utf-8') as f: json.dump(v,f,ensure_ascii=False,indent=2); f.write('\n')
def bank():
    q,k,p=(load(BANK/f'{n}.json') for n in ('questions','keys','pairs')); ids=[x['id'] for x in q]
    if len(ids)!=len(set(ids)) or set(ids)!=set(k) or any(x['verdict'] not in {'T','F','U'} for x in k.values()):raise ValueError('invalid bank')
    for row in p:
        a,b,c=row['ids']; va,vb,vc=[k[i]['verdict'] for i in (a,b,c)]
        if va!=vb or va==vc or 'U' in (va,vb,vc):raise ValueError('invalid semantic triplet')
    return q,k,p
def export(seed):
    q,_,_=bank(); random.Random(seed).shuffle(q); data={'seed':seed,'questions':q}; data['exam_id']=hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True).encode()).hexdigest();return data
def grade(exam,answers):
    q,k,p=bank(); expected=export(exam['seed']);
    if exam!=expected or answers['exam_id']!=exam['exam_id']:raise ValueError('exam mismatch')
    pred=answers['judgments']; valid=set(k)
    if not isinstance(pred,dict) or not set(pred)<=valid or any(v not in ('T','F','U') for v in pred.values()):raise ValueError('invalid judgment')
    correct=lambda i:pred.get(i)==k[i]['verdict']; n=len(k); equiv=sum(correct(a) and correct(b) for a,b,c in (x['ids'] for x in p)); contrast=sum(correct(a) and correct(c) for a,b,c in (x['ids'] for x in p)); u=[i for i in k if k[i]['verdict']=='U']; false_u=sum(v=='U' and k[i]['verdict']!='U' for i,v in pred.items());
    return {'total':n,'answered':len(pred),'correct':sum(map(correct,k)),'equivalent_pairs_both_correct':equiv,'contrast_pairs_both_correct':contrast,'pair_total':len(p),'unresolved_correct':sum(map(correct,u)),'unresolved_total':len(u),'unnecessary_unresolved':false_u,'missed':[i for i in k if not correct(i)]}
if __name__=='__main__':
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True); a=sub.add_parser('export');a.add_argument('--seed',type=int,default=42);a.add_argument('--out',required=True);g=sub.add_parser('grade');g.add_argument('--exam',required=True);g.add_argument('--answers',required=True);g.add_argument('--out',required=True);x=p.parse_args();dump(x.out,export(x.seed) if x.cmd=='export' else grade(load(x.exam),load(x.answers)))
