"""Final documentary RTM challenge (stdlib only; no product execution).
Usage: python3 -B verify_final.py BASELINE RTM_DIR PILOT_DIR
Separate from the generator and WP02 output validator. Does not use expected
export digests to reject changed test inputs; verify the manifest separately.
"""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

import csv, json, re, hashlib, sys
from pathlib import Path
from collections import Counter, defaultdict
R,O,P=map(Path,sys.argv[1:]); D=R/'docs/requirements'; B='01141ad679a2f6f258f85cc2b6b86fd635d714d7'
def load(p):
    with p.open(encoding='utf-8',newline='') as f:
        rd=csv.DictReader(f,strict=True); rows=list(rd)
        assert len(set(rd.fieldnames))==len(rd.fieldnames) and all(None not in x and None not in x.values() for x in rows)
        return rows
def tab(n): return load(D/n)
def index(a,*fields):
    z={tuple(x[f] for f in fields):x for x in a}; assert len(z)==len(a); return z
def parts(x): return set(x.split(';'))-{''}
def join(a): return ';'.join(sorted(set(a)))
def ck(label,condition):
    print(label+': '+('PASS' if condition else 'FAIL'),flush=True); assert condition,label
def sha(x): return hashlib.sha256(x).hexdigest()
M=index(load(O/'requirements-traceability-matrix.csv'),'requirement_id','requirement_version')
E=load(O/'requirements-traceability-relations.csv')
cat={}; catpath={}
for n in ['functional-requirements-catalogue.csv','non-functional-requirements-catalogue.csv']:
    for k,v in index(tab(n),'requirement_id','version').items():
        assert k not in cat
        cat[k]=v;catpath[k]='docs/requirements/'+n
S=index(tab('wp05-source-association-review.csv'),'point_id','requirement_id','candidate_version')
A=index(tab('wp05-final-owner-acceptance-register.csv'),'requirement_id','version')
V=index(tab('requirements-verification-case-catalogue.csv'),'case_id','case_version')
Q=tab('requirements-acceptance-verification-matrix.csv'); C=tab('requirements-verification-criterion-register.csv')
Dg=tab('wp05-open-decisions.csv')
ck('F01 Exact approval and all canonical execution/decision records truthful',set(M)==set(A)==set(cat) and all(x['execution_status']=='NOT_TESTED' for x in V.values()) and all(x['product_execution']=='NOT_TESTED' for x in S.values()) and all(x['product_execution']=='NOT_TESTED' for x in A.values()) and len(Dg)==24 and all(x['status']=='OPEN' for x in Dg))
def reqref(k):return '@'.join(k)
# Verify locators actually belong to originating row/target, not just existing.
scopetypes={'IN_MODULE','IN_SCENARIO','USES_CAPABILITY','REFERENCES_GATE','TARGET_PHASE'}
gov_pat=r'(?<![\w-])(?:D-\d{3}|RD-\d{3}|DEC-\d{3}|SM-\d{3}|WS-DEC-\d{3}|VSC-DEC-\d{3})(?![\w-])'
charter=R/'docs/governance/master-project-charter.md'
gov={}
for l in charter.read_text().splitlines():
    p=l.split('|')
    if len(p)==5 and re.fullmatch(r'(?:D|RD|DEC)-\d{3}',p[1].strip()):
        gov[p[1].strip()]=('docs/governance/master-project-charter.md',p[1].strip(),'decision disposition',p[3].strip())
gov['SM-002']=('docs/requirements/source-mapping-review.md','SM-002','Owner decision authority and disposition','Owner approved disposition 2026-12-21; transversal S02/S03; no fourth scenario')
for k in ['WS-DEC-001','VSC-DEC-001']:
    gov[k]=('docs/development/environment-baseline.md',k,'decision section','Approved workspace/editor decision; formal ADR remains pending (REQ-BASE-001)')
g_expected={(k,i) for k,x in cat.items() for i in re.findall(gov_pat,x['dependencies'])}
g_actual=set(); counts=Counter()
for x in E:
    k=(x['from_id'],x['from_version']); t=x['relation_type']; dest=(x['to_id'],x['to_version']); ref=reqref(k)
    paths=x['source_path'].split(';'); keys=x['source_row_key'].split(';'); fields=x['source_field'].split(';')
    assert len(paths)==len(keys)==len(fields)
    actual=list(zip(paths,keys,fields))
    if t=='PLANNED_VERIFICATION_PHASE':
        exp=[('docs/requirements/requirements-verification-case-catalogue.csv',ref,'responsible_phase')]
    elif t in scopetypes or t=='FINAL_VERIFICATION_PHASE':
        exp=[(catpath[k],ref,'scope_links')]
        if t in scopetypes: counts[k]+=1
        if t=='FINAL_VERIFICATION_PHASE' and x['qualifier']=='APPROVED_FINAL_RULE':
            exp += [('docs/governance/development-roadmap.md','Phase 10','milestone M10'),('docs/requirements/requirements-quality-review-report.md','Reproduce the current approved documentary projection','target_phase Phase 10')]
    elif t=='DEPENDS_ON_REQUIREMENT':
        exp=[(catpath[k],ref,'dependencies')]
    elif t=='SUBJECT_TO_DECISION_GROUP':
        exp=[('docs/requirements/wp05-backward-reconciliation.csv',ref,'current_decision_refs'),('docs/requirements/wp05-open-decisions.csv',dest[0],'status')]
    elif t=='CONDITIONAL_SELECTION':
        exp=[('docs/requirements/wp05-backward-reconciliation.csv',ref,'prior_review_version/current_version'),('docs/requirements/wp05-conditional-dispositions-retained.csv',reqref(dest),'final_owner_disposition'),('docs/requirements/wp05-final-owner-acceptance-register.csv',ref,'scope_of_approval')]
    elif t=='REFERENCES_GOVERNANCE_DECISION':
        p,key,field,qual=gov[dest[0]]; exp=[(catpath[k],ref,'dependencies'),(p,key,field)]
        assert x['qualifier']==qual,('governance qualifier',k,dest)
        g_actual.add((k,dest[0]))
    else: raise AssertionError(('unknown relation',t))
    assert actual==sorted(exp),('specific provenance locator',k,t,dest,actual,exp)
ck('F02 Exact edge-bound provenance tuples and exact governance-relation sets',g_actual==g_expected and len(g_actual)==54 and len(E)==7219)
L=index(load(O/'evidence/scope-normalisation-ledger.csv'),'requirement_id','requirement_version')
res=load(O/'evidence/scope-residual-register.csv')
ck('F03 Scope ledgers exact origin, count and retained notes',set(L)==set(M) and all(x['source_path']==catpath[k] and int(x['typed_scope_edges'])==counts[k] and x['raw_scope_links']==cat[k]['scope_links'] and x['qualification']==M[k]['scope_qualification'] for k,x in L.items()) and len(res)==507 and len({(x['requirement_id'],x['requirement_version'],x['classification'],x['phrase']) for x in res})==507 and all(x['classification']+': '+x['phrase'] in M[(x['requirement_id'],x['requirement_version'])]['scope_qualification'] for x in res))
# Pilot canonical projections independently verified against original records.
byid={k[0]:k for k in M}
qby=defaultdict(list); sby=defaultdict(list)
for x in Q: qby[(x['requirement_id'],x['requirement_version'])].append(x)
for k,x in S.items(): sby[k[1:]].append(x)
def trace(k):
    return join(x['criterion_id'] for x in qby[k]),join(x['criterion_id']+'→'+x['case_id']+'@'+x['case_version'] for x in qby[k])
original=index(tab('wp05-s01-chain-context.csv'),'context_id','requirement_id')
pilot=index(load(P/'s01-pilot-context-trace.csv'),'context_stage','requirement_ref')
ids={k[1] for k in original}
expected={(g,reqref(byid[k])) for g,k in original}
ck('F04 Exact context membership',set(pilot)==expected and len(pilot)==45 and len(ids)==33)
for (g,k),x in original.items():
    key=byid[k]; a=M[key]; y=pilot[g,reqref(key)]; c,e=trace(key)
    assert x['version']==key[1] and x['statement']==cat[key]['statement'] and x['acceptance_criteria']==cat[key]['acceptance_criteria'] and x['scope']==cat[key]['scope_links']
    assert y['approved_row_sha256']==a['approved_row_sha256'] and y['scope_as_written']==x['scope'] and y['scope_qualification']==a['scope_qualification']
    assert y['criterion_ids']==c and y['canonical_criterion_case_refs']==e and y['open_decision_group_ids']==a['decision_group_ids'] and y['planned_verification_phases']==a['verification_phase_ids']
    assert y['full_source_refs']==join(z['point_id'] for z in sby[key] if z['final_documentary_approved_coverage']=='ELIGIBLE_FULL')
    assert y['s01_scope_boundary']==('EXPANSION_BOUNDARY_NOT_S01_CREDIT' if k in ['FR-075','FR-097'] else 'CONTEXT_ONLY_NOT_NEW_SCOPE')
    assert y['execution_status']=='NOT_TESTED' and y['lifecycle_trace_status']=='PLANNED' and y['baseline_commit']==B and y['provenance']=='docs/requirements/wp05-s01-chain-context.csv|'+g+'|'+k
ck('F05 Context projections exact including expansion boundary and nonexecution',True)
# Extract the exact early-validation point references directly from the document.
pts=set(re.findall(r'`([A-Z][A-Z0-9-]+/[a-z0-9-]+)`',(D/'s01-early-validation.md').read_text()))
pview=index(load(P/'s01-pilot-source-trace.csv'),'point_id','requirement_ref')
expected={(p,reqref((i,v))) for p,i,v in S if p in pts}
ck('F06 All selected point associations exact, no invented source edge',set(pview)==expected and len(pts)==22 and len(pview)==73)
within={p for p,i,v in S if p in pts and i in ids and S[p,i,v]['final_documentary_approved_coverage']=='ELIGIBLE_FULL'}
for (p,ref),y in pview.items():
    key=tuple(ref.split('@')); a=M[key]; x=S[p,*key]; c,e=trace(key)
    assert y['extent']==x['candidate_extent'] and y['credit']==x['final_documentary_approved_coverage'] and y['selected_context']==('YES' if key[0] in ids else 'NO') and y['context_full_available']==('YES' if p in within else 'NO')
    assert y['criterion_ids']==c and y['canonical_criterion_case_refs']==e and y['open_decision_group_ids']==a['decision_group_ids'] and y['product_execution']=='NOT_TESTED' and y['baseline_commit']==B
    assert y['origin']=='docs/requirements/wp05-source-association-review.csv|'+p+'|'+key[0]
ck('F07 Source view preserves exact credit, six outside-context points and status',len(within)==16 and {p for p,ref in pview if pview[p,ref]['credit']=='ELIGIBLE_FULL'}==pts and Counter(x['credit'] for x in pview.values())=={'ELIGIBLE_FULL':39,'NOT_CREDITED':34})
worked=index(load(P/'s01-pilot-worked-case-designs.csv'),'requirement_ref','criterion_id','case_ref')
sel={'AV-FR-051-01','AV-FR-051-03','AV-FR-029-02','AV-FR-030-02','AV-FR-039-01','AV-FR-039-02','AV-FR-040-01','AV-FR-040-02','AV-FR-058-06','AV-FR-058-07'}
qmap={(reqref((x['requirement_id'],x['requirement_version'])),x['criterion_id'],reqref((x['case_id'],x['case_version']))):x for x in Q if x['case_id'] in sel}
ck('F08 Worked verification design edges exact',set(worked)==set(qmap) and len(worked)==10)
for k,y in worked.items():
    c=V[tuple(k[2].split('@'))]
    assert y['case_title']==c['title'] and y['expected_result']==c['expected_result'] and y['responsible_phase']==c['responsible_phase'] and y['decision_refs']==c['decision_refs'] and y['product_execution']=='NOT_TESTED' and y['relation']=='CANONICAL_CASE_DESIGN_ONLY' and y['baseline_commit']==B
# Sample identities are not product endpoints. Check edges and exact pointers.
fixture=D/'examples/s01-mfa.json'; raw=fixture.read_bytes(); j=json.loads(raw)
expected_sample={
 ('main','R1','E1'),('main','R1','T1'),('main','R1','C1'),('main','F1','C1'),('main','F1','E1'),('main','K1','F1'),('main','A1','K1'),('main','R2','A1'),('main','R2','E2'),('main','R2','T1'),('main','R2','C1'),('main','P1','F1'),('main','P1','A1'),('main','P1','E2'),('alternative','R0','E0'),('alternative','R0','T1'),('alternative','R0','C1')}
g=index(load(P/'s01-pilot-fixture-trace.csv'),'branch','from_sample_id','to_sample_id')
def get(pointer):
    v=j
    for p in pointer.strip('/').split('/'):v=v[p]
    return v
ck('F09 Sample-only graph identities and separated alternative',set(g)==expected_sample and len(g)==17)
for k,x in g.items():
    assert get(x['from_json_pointer'])==k[1] and get(x['to_json_pointer'])==k[2]
    assert x['classification']=='DOCUMENTARY_SAMPLE_ONLY' and x['product_execution']=='NOT_TESTED' and x['dataset_version']==j['context']['dataset_version'] and x['fixture_sha256']==sha(raw)
for n in ['initial','alternative','retest']:
    b=j[n]; snap=b['snapshot']
    assert sha(json.dumps(snap,sort_keys=True,separators=(',',':')).encode())==b['sha256']
    assert all(snap[k]==j['context'][k] for k in ['asset','account','policy','control_id','test_id'])
ck('F10 Sample scope, absence, observation and closure distinct',j['context']['simulation_flag'] is True and j['report']['simulation_flag'] is True and j['initial']['snapshot']['mfa_enforced'] is False and 'mfa_enforced' not in j['alternative']['snapshot'] and j['retest']['snapshot']['mfa_enforced'] is True and [j[n]['expected_check'] for n in ('initial','alternative','retest')]==['fail','not_run','pass'] and j['initial']['snapshot']['collected_at']<j['treatment']['changed_at']<j['retest']['snapshot']['collected_at']<j['report']['reviewed_at'] and j['report']['decision']=='close action' and j['report']['requirement_assessment']=='not_assessed' and j['report']['risk_reassessment']=='pending')
print('PASS: supplemental documentary checks; not independent human approval.')
