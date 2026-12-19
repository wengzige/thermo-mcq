#!/usr/bin/env python3
# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Data/routing and scoring tests only; does not test model semantic comprehension or speed."""
import copy, json, re, sys
import semantic_eval as s
r=s.ROOT; checks=[]
def check(name,x):checks.append({'name':name,'pass':bool(x)})
def rejects(f):
    try:f();return False
    except (ValueError,KeyError,TypeError):return True
q,k,p=s.bank(); check('60 statements, 18 triplets, 6 unresolved',len(q)==60 and len(p)==18 and sum(v['verdict']=='U' for v in k.values())==6)
check('all chapters represented',{x['chapter'] for x in q}==set(range(1,12)))
full=(r/'references/exam/concept-discriminators.md').read_text(encoding='utf-8'); rules=set(re.findall(r'^- (C\d\d-\d\d)',full,re.M)); allsplit=[]
for n in range(1,12):
    t=(r/f'references/exam/chapter-{n:02d}.md').read_text(encoding='utf-8'); ids=re.findall(r'^- (C\d\d-\d\d)',t,re.M); allsplit.extend(ids); check('chapter %s exact rule IDs'%n,set(ids)=={i for i in rules if int(i[1:3])==n})
check("all catalogued rules appear once across split cards", len(allsplit) == len(set(allsplit)) == len(rules) == 81)
for row in p:
    a,b,c=row['ids']; check(a+' pair contract and rule reference',row['rule'] in rules and k[a]['verdict']==k[b]['verdict']!=k[c]['verdict'])
exam=s.export(42); ans={'exam_id':exam['exam_id'],'judgments':{i:x['verdict'] for i,x in k.items()}}; grade=s.grade(exam,ans)
check('reference fixture scores all 60, not model test',grade['correct']==60 and grade['equivalent_pairs_both_correct']==18 and grade['contrast_pairs_both_correct']==18 and grade['unresolved_correct']==6)
for seed in [1,5,99]:
    e=s.export(seed);check('shuffled exam '+str(seed),e['exam_id']!=exam['exam_id'] and set(x['id'] for x in e['questions'])==set(k) and s.grade(e,dict(ans,exam_id=e['exam_id']))['correct']==60)
for id in ['S01b','S07a','S10c','U01']:
    wrong=copy.deepcopy(ans); wrong['judgments'][id]='F' if k[id]['verdict']=='T' else 'T'; check('single changed verdict '+id,s.grade(exam,wrong)['correct']==59 and s.grade(exam,wrong)['missed']==[id])
wrong=copy.deepcopy(ans); wrong['judgments']['S01b']='U'; check('unnecessary ambiguity counted',s.grade(exam,wrong)['unnecessary_unresolved']==1 and s.grade(exam,wrong)['equivalent_pairs_both_correct']==17)
wrong=copy.deepcopy(ans); wrong['judgments'].pop('U01');check('unanswered not correct',s.grade(exam,wrong)['answered']==59 and s.grade(exam,wrong)['unresolved_correct']==5)
check('wrong exam rejected',rejects(lambda:s.grade(exam,dict(ans,exam_id='bad'))));wrong=copy.deepcopy(ans);wrong['judgments']['S01a']='maybe';check('invalid label rejected',rejects(lambda:s.grade(exam,wrong)));wrong=copy.deepcopy(ans);wrong['judgments']['fake']='T';check('unknown ID rejected',rejects(lambda:s.grade(exam,wrong)))
tamper=copy.deepcopy(exam);tamper['questions'][0]['statement']+='!';check('tampered prompt rejected',rejects(lambda:s.grade(tamper,ans)))
report={'scope':'reference fixture, split-card, scoring and permutation checks; no new LLM inference or latency benchmark','total':len(checks),'passed':sum(x['pass'] for x in checks),'checks':checks};print(json.dumps(report,ensure_ascii=False,indent=2));sys.exit(0 if report['total']==report['passed'] else 1)
