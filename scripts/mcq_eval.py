#!/usr/bin/env python3
# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Offline exam exporter and exact-set scorer. No API calls, no semantic grading.
Use export to prepare a blind-to-key exam; give ONLY exported exam to the agent.
Grade explicit selected and unresolved labels against the same exam seed.
"""
from pathlib import Path
import argparse, hashlib, json, random, sys
ROOT=Path(__file__).resolve().parent.parent
BANK=ROOT/'assets'/'assessment'

def load(p):
    def reject_dupes(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate JSON property: '+k)
            d[k]=v
        return d
    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=reject_dupes,parse_constant=lambda s: (_ for _ in ()).throw(ValueError('nonfinite JSON: '+s)))

def save(p,obj):
    p=Path(p)
    with p.open('x',encoding='utf-8') as f: json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')

def validate_bank(qs,ks):
    if not isinstance(qs,list) or not qs or not isinstance(ks,list): raise ValueError('empty or invalid bank')
    ids=[q['id'] for q in qs]; kid=[k['id'] for k in ks]
    if len(ids)!=len(set(ids)) or len(kid)!=len(set(kid)) or set(ids)!=set(kid): raise ValueError('duplicate or inconsistent question IDs')
    keys={k['id']:k for k in ks}
    for q in qs:
        k=keys[q['id']]; labs=[x['label'] for x in q['options']]; texts=[x['text'] for x in q['options']]
        if q['target'] not in ('true','false') or q['kind']!='multiple' or not q['stem'].strip(): raise ValueError('invalid question '+q['id'])
        if len(labs)<2 or labs!=[chr(65+i) for i in range(len(labs))] or len(labs)>26 or len(texts)!=len(set(texts)) or not all(t.strip() for t in texts): raise ValueError('invalid option labels or text '+q['id'])
        if set(k['truth'])!=set(labs) or set(k['reason'])!=set(labs) or not set(k['truth'].values())<={'TRUE','FALSE','UNRESOLVED'} or not all(k['reason'][a].strip() for a in labs): raise ValueError('invalid truth key '+q['id'])
        target={'true':'TRUE','false':'FALSE'}[q['target']]
        if k['selected']!=[a for a in labs if k['truth'][a]==target] or k['unresolved']!=[a for a in labs if k['truth'][a]=='UNRESOLVED']: raise ValueError('selected/unknown inconsistent with truth '+q['id'])
    return keys

def make_exam(qs,ks,seed,chapters=None):
    keys=validate_bank(qs,ks); rng=random.Random(seed)
    subset=[q for q in qs if chapters is None or set(q['chapters']) & set(chapters)]
    if not subset: raise ValueError('no questions for selected chapters')
    rng.shuffle(subset); questions=[]; expected={}
    for q in subset:
        opts=list(q['options']); rng.shuffle(opts); mapping={x['label']:chr(65+i) for i,x in enumerate(opts)}
        # Preserve IDs and exact option text, change only option label and presentation order.
        questions.append({'id':q['id'],'kind':q['kind'],'target':q['target'],'stem':q['stem'],'options':[{'label':mapping[x['label']],'text':x['text']} for x in opts]})
        old=keys[q['id']]; expected[q['id']]={'selected':sorted(mapping[x] for x in old['selected']),'unresolved':sorted(mapping[x] for x in old['unresolved']),'valid_labels':sorted(mapping.values()),'rules':old['rules']}
    exam_id=hashlib.sha256(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return {'exam_id':exam_id,'seed':seed,'question_count':len(questions),'chapters':sorted(set(chapters)) if chapters else None,'instructions':'Return only a JSON object with exam_id and answers. Each answer has id, selected (array of labels to select), unresolved (array of genuinely unresolved labels). Preserve original IDs; never force an option count. For negative questions select explicitly false options. Do not read the answer key.','questions':questions},expected

def grade(exam,expected,pred):
    if not isinstance(pred,dict) or set(pred)!={'exam_id','answers'} or pred['exam_id']!=exam['exam_id'] or not isinstance(pred['answers'],list): raise ValueError('invalid answer envelope or exam ID mismatch')
    submitted={}
    for a in pred['answers']:
        if not isinstance(a,dict) or set(a)!={'id','selected','unresolved'} or not isinstance(a['id'],str): raise ValueError('invalid answer record')
        id=a['id']
        if id not in expected or id in submitted: raise ValueError('unknown/duplicate question ID '+id)
        for field in ('selected','unresolved'):
            v=a[field]
            if not isinstance(v,list) or not all(isinstance(x,str) for x in v) or len(v)!=len(set(v)) or not set(v)<=set(expected[id]['valid_labels']): raise ValueError('invalid '+field+' labels for '+id)
        if set(a['selected'])&set(a['unresolved']): raise ValueError('selected/unresolved overlap '+id)
        submitted[id]=a
    rows=[]
    for id,k in expected.items():
        s=set(submitted.get(id,{}).get('selected',[])); u=set(submitted.get(id,{}).get('unresolved',[])); es=set(k['selected']); eu=set(k['unresolved']); answered=id in submitted
        rows.append({'id':id,'answered':answered,'exact_selected':answered and s==es,'exact_with_uncertainty':answered and s==es and u==eu,'extra_selected':sorted(s-es),'missed_selected':sorted(es-s),'extra_unresolved':sorted(u-eu),'missed_unresolved':sorted(eu-u),'rules':k['rules'],'expected_selected':sorted(es),'expected_unresolved':sorted(eu)})
    n=len(rows); m=sum(r['exact_selected'] for r in rows); strict=sum(r['exact_with_uncertainty'] for r in rows)
    return {'scope':'exact label-set benchmark; not semantic grading or real exam certification','total':n,'answered':len(submitted),'exact_selected':m,'exact_selected_rate':m/n,'exact_with_uncertainty':strict,'exact_with_uncertainty_rate':strict/n,'extra_selected_count':sum(len(r['extra_selected']) for r in rows),'missed_selected_count':sum(len(r['missed_selected']) for r in rows),'extra_unresolved_count':sum(len(r['extra_unresolved']) for r in rows),'missed_unresolved_count':sum(len(r['missed_unresolved']) for r in rows),'details':rows}

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    e=sub.add_parser('export');e.add_argument('--seed',type=int,default=20261209);e.add_argument('--chapters',type=int,nargs='+');e.add_argument('--out',required=True)
    g=sub.add_parser('grade');g.add_argument('--exam',required=True);g.add_argument('--answers',required=True);g.add_argument('--out')
    args=p.parse_args();qs=load(BANK/'questions.json');ks=load(BANK/'keys.json')
    if args.command=='export':
        if args.chapters and any(c not in range(1,12) for c in args.chapters): raise ValueError('chapters must be 1..11')
        exam,_=make_exam(qs,ks,args.seed,args.chapters);save(args.out,exam);print('Exported',exam['question_count'],'questions to',args.out)
    else:
        exam_file=load(args.exam);exam,expected=make_exam(qs,ks,exam_file['seed'],exam_file['chapters']);
        if exam!=exam_file: raise ValueError('exported exam contents or bank changed; do not grade mismatched version')
        result=grade(exam,expected,load(args.answers))
        if args.out:save(args.out,result)
        else:print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,TypeError,OSError) as exc:print('Rejected:',exc,file=sys.stderr);sys.exit(2)
