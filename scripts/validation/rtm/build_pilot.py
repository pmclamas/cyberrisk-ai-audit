"""Documentary derivation; standard library only. Usage: python3 -B build_pilot.py BASELINE WP02 OUTPUT."""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

import csv, json, hashlib, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime
root, wp02, out = map(Path, sys.argv[1:])
r = root / 'docs/requirements'
out.mkdir(parents=True, exist_ok=True)
def read(p):
    with p.open(encoding='utf-8', newline='') as f: return list(csv.DictReader(f))
def write(name, rows):
    assert rows
    with (out / name).open('w', encoding='utf-8', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
def sha(b): return hashlib.sha256(b).hexdigest()
def by(xs,k):
    d={x[k]:x for x in xs}; assert len(d)==len(xs); return d
def split(x): return set(x.split(';'))-{''}
def joined(xs): return ';'.join(sorted(set(xs)))
def key(x): return x['requirement_id']+'@'+x['requirement_version']
mfile=wp02/'requirements-traceability-matrix.csv'; lfile=wp02/'requirements-traceability-relations.csv'
assert sha(mfile.read_bytes())=='4ba26c0e23b41ed0a96a79355edfdd1bdce36d8e9be6a7ade3e747b6da173f49'
assert sha(lfile.read_bytes())=='a59ca46ae8ad115651854297b74868afca5ceabce02092262c52665712eee367'
assert sha((wp02/'rtm-baseline-manifest.json').read_bytes())=='816fa406124c111acaed02785cc73b4d4ced48b286a3c98ff28bdf48390a2173'
m=by(read(mfile),'requirement_id'); rel=read(lfile)
assert len(m)==198 and len(rel)==7219
baseline='01141ad679a2f6f258f85cc2b6b86fd635d714d7'
future=['design_ref','adr_ref','issue_ref','implementation_ref','verification_execution_ref','evidence_ref','product_owner_acceptance_ref']
future_rel={'DESIGNED_BY','TRACKED_BY','IMPLEMENTED_BY','EXECUTED_BY','PRODUCES_EVIDENCE','ACCEPTED_BY'}
assert all(x['baseline_commit']==baseline and x['execution_status']=='NOT_TESTED' and x['lifecycle_trace_status']=='PLANNED' and all(x[f]=='Not yet available' for f in future) for x in m.values())
assert not any(x['relation_type'] in future_rel for x in rel)
cat=by(read(r/'functional-requirements-catalogue.csv')+read(r/'non-functional-requirements-catalogue.csv'),'requirement_id')
approval=by(read(r/'wp05-final-owner-acceptance-register.csv'),'requirement_id')
ctx=read(r/'wp05-s01-chain-context.csv')
av=read(r/'requirements-acceptance-verification-matrix.csv')
cases={(x['case_id'],x['case_version']):x for x in read(r/'requirements-verification-case-catalogue.csv')}
crit=read(r/'requirements-verification-criterion-register.csv')
src=read(r/'wp05-source-association-review.csv'); inv=by(read(r/'coverage-inventory.csv'),'point_id')
av_by=defaultdict(list); src_by=defaultdict(list)
for x in av: av_by[x['requirement_id']].append(x)
for x in src: src_by[x['requirement_id']].append(x)
def links(k):
    q=av_by[k]
    assert all(x['requirement_version']==m[k]['requirement_version'] for x in q)
    assert all(cases[(x['case_id'],x['case_version'])]['execution_status']=='NOT_TESTED' for x in q)
    return (joined(x['criterion_id'] for x in q),joined(x['criterion_id']+'→'+x['case_id']+'@'+x['case_version'] for x in q))
ids={x['requirement_id'] for x in ctx}
assert len(ctx)==45 and len(ids)==33 and len({(x['context_id'],x['requirement_id']) for x in ctx})==45
context_rows=[]
for x in ctx:
    k=x['requirement_id']; a=m[k]; b=cat[k]; c=approval[k]; criteria,edges=links(k)
    assert x['version']==a['requirement_version']==b['version']==c['version']
    assert sha(json.dumps(b,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==a['approved_row_sha256']==c['approved_row_sha256']
    assert x['statement']==b['statement'] and x['acceptance_criteria']==b['acceptance_criteria'] and x['scope']==b['scope_links']
    assert split(criteria)==split(x['criterion_ids']) and split(edges)==split(x['case_relation_refs'])
    assert split(x['decision_refs'])==split(a['decision_group_ids'])
    assert x['design_state']=='CONTEXT_ONLY_NOT_NEW_LINK' and x['execution']=='NOT_TESTED'
    context_rows.append(dict(context_stage=x['context_id'],requirement_ref=key(a),approved_row_sha256=a['approved_row_sha256'],scope_as_written=x['scope'],scope_qualification=a['scope_qualification'],s01_scope_boundary='EXPANSION_BOUNDARY_NOT_S01_CREDIT' if k in {'FR-075','FR-097'} else 'CONTEXT_ONLY_NOT_NEW_SCOPE',full_source_refs=joined(z['point_id'] for z in src_by[k] if z['final_documentary_approved_coverage']=='ELIGIBLE_FULL'),criterion_ids=criteria,canonical_criterion_case_refs=edges,open_decision_group_ids=a['decision_group_ids'],planned_verification_phases=a['verification_phase_ids'],execution_status='NOT_TESTED',lifecycle_trace_status='PLANNED',provenance='docs/requirements/wp05-s01-chain-context.csv|'+x['context_id']+'|'+k,baseline_commit=baseline))
write('s01-pilot-context-trace.csv',context_rows)
points=re.findall(r'`([A-Z][A-Z0-9-]+/[a-z0-9-]+)`',(r/'s01-early-validation.md').read_text())
assert len(points)==len(set(points))==22 and set(points)<=set(inv)
source_rows=[]; scopes=Counter()
for p in points:
    all_s=[z for z in src if z['point_id']==p]
    full=[z for z in all_s if z['final_documentary_approved_coverage']=='ELIGIBLE_FULL']
    assert full
    inside=[z for z in full if z['requirement_id'] in ids]
    scopes['with_context_full' if inside else 'outside_context_only']+=1
    for z in all_s:
        k=z['requirement_id']; a=m[k]; criteria,edges=links(k)
        assert z['candidate_version']==a['requirement_version']
        source_rows.append(dict(point_id=p,requirement_ref=key(a),extent=z['candidate_extent'],credit=z['final_documentary_approved_coverage'],selected_context='YES' if k in ids else 'NO',context_full_available='YES' if inside else 'NO',criterion_ids=criteria,canonical_criterion_case_refs=edges,open_decision_group_ids=a['decision_group_ids'],product_execution='NOT_TESTED',origin='docs/requirements/wp05-source-association-review.csv|'+p+'|'+k,baseline_commit=baseline))
write('s01-pilot-source-trace.csv',source_rows)
# Real, independently fetched synthetic example. IDs belong to sample only.
fp=r/'examples/s01-mfa.json'; raw=fp.read_bytes()
assert sha(raw)=='f234164b18665aec974ec424fce3f6ac2347081163c557d69e89e742743258ff'
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='39779daade6b650aad40fa16209e0e30b1f4ae42'
d=json.loads(raw); c=d['context']; assert c['simulation_flag'] is True and d['report']['simulation_flag'] is True
for n, expected in [('initial','fail'),('alternative','not_run'),('retest','pass')]:
    block=d[n]; s=block['snapshot']
    assert sha(json.dumps(s,sort_keys=True,separators=(',',':')).encode())==block['sha256']
    assert block['expected_check']==expected
    for f in ['asset','account','policy','control_id','test_id']: assert s[f]==c[f]
assert d['initial']['snapshot']['mfa_enforced'] is False
assert 'mfa_enforced' not in d['alternative']['snapshot']
assert d['retest']['snapshot']['mfa_enforced'] is True
assert d['finding']['review']=='confirmed' and d['report']['decision']=='close action'
assert d['report']['requirement_assessment']=='not_assessed' and d['report']['risk_reassessment']=='pending'
def ptr(s):
    v=d
    for part in s.strip('/').split('/'): v=v[part]
    return v
# Each link asserts an identity in the sample; implied chronology only is not a link.
graph=[
('main','R1','E1','snapshot contains','/initial/snapshot/audit_run_id','/initial/snapshot/evidence_id'),
('main','R1','T1','sampled test','/initial/snapshot/audit_run_id','/initial/snapshot/test_id'),
('main','R1','C1','sampled control','/initial/snapshot/audit_run_id','/initial/snapshot/control_id'),
('main','F1','C1','finding control','/finding/id','/finding/control_id'),
('main','F1','E1','finding evidence','/finding/id','/finding/evidence_id'),
('main','K1','F1','risk finding','/risk/id','/risk/finding'),
('main','A1','K1','treatment risk','/treatment/id','/treatment/risk'),
('main','R2','A1','retest of','/retest/snapshot/audit_run_id','/retest/snapshot/retest_of'),
('main','R2','E2','snapshot contains','/retest/snapshot/audit_run_id','/retest/snapshot/evidence_id'),
('main','R2','T1','sampled test','/retest/snapshot/audit_run_id','/retest/snapshot/test_id'),
('main','R2','C1','sampled control','/retest/snapshot/audit_run_id','/retest/snapshot/control_id'),
('main','P1','F1','report finding','/report/id','/report/finding'),
('main','P1','A1','report action','/report/id','/report/action'),
('main','P1','E2','report retest evidence','/report/id','/report/retest_evidence'),
('alternative','R0','E0','snapshot contains','/alternative/snapshot/audit_run_id','/alternative/snapshot/evidence_id'),
('alternative','R0','T1','sampled test','/alternative/snapshot/audit_run_id','/alternative/snapshot/test_id'),
('alternative','R0','C1','sampled control','/alternative/snapshot/audit_run_id','/alternative/snapshot/control_id')]
graph_rows=[]
for branch,a,b,typ,ap,bp in graph:
    assert ptr(ap)==a and ptr(bp)==b
    graph_rows.append(dict(branch=branch,from_sample_id=a,relation=typ,to_sample_id=b,from_json_pointer=ap,to_json_pointer=bp,dataset_version=c['dataset_version'],classification='DOCUMENTARY_SAMPLE_ONLY',product_execution='NOT_TESTED',fixture_sha256=sha(raw)))
assert d['finding']['evidence_id']==d['initial']['snapshot']['evidence_id']
assert d['risk']['finding']==d['finding']['id'] and d['treatment']['risk']==d['risk']['id']
assert d['report']['finding']==d['finding']['id'] and d['report']['action']==d['treatment']['id']==d['retest']['snapshot']['retest_of']
assert d['report']['retest_evidence']==d['retest']['snapshot']['evidence_id']
assert all(a<b for a,b in zip([d['initial']['snapshot']['collected_at'],d['treatment']['changed_at'],d['retest']['snapshot']['collected_at']],[d['treatment']['changed_at'],d['retest']['snapshot']['collected_at'],d['report']['reviewed_at']]))
# Backward traversal follows record references and inverse same-snapshot link; branches distinct.
assert all(any(a==p and b==q for branch,a,b,*_ in graph if branch=='main') for p,q in [('P1','E2'),('P1','A1'),('R2','E2'),('R2','A1'),('A1','K1'),('K1','F1'),('F1','E1'),('R1','E1'),('F1','C1'),('R1','T1')])
assert not ({a for branch,a,*_ in graph if branch=='alternative'}|{b for branch,a,b,*_ in graph if branch=='alternative'})&{'F1','K1','A1','P1','R1','R2','E1','E2'}
write('s01-pilot-fixture-trace.csv',graph_rows)
# Worked example joins exact canonical edges, not case executions.
selection={'FR-051':['AV-FR-051-01','AV-FR-051-03'],'FR-029':['AV-FR-029-02'],'FR-030':['AV-FR-030-02'],'FR-039':['AV-FR-039-01','AV-FR-039-02'],'FR-040':['AV-FR-040-01','AV-FR-040-02'],'FR-058':['AV-FR-058-06','AV-FR-058-07']}
worked=[]
for k, sel in selection.items():
    for x in av_by[k]:
        if x['case_id'] not in sel: continue
        p=cases[(x['case_id'],x['case_version'])]
        worked.append(dict(requirement_ref=key(m[k]),criterion_id=x['criterion_id'],case_ref=x['case_id']+'@'+x['case_version'],case_title=p['title'],expected_result=p['expected_result'],responsible_phase=p['responsible_phase'],decision_refs=p['decision_refs'],product_execution=p['execution_status'],relation='CANONICAL_CASE_DESIGN_ONLY',baseline_commit=baseline))
assert {z['case_ref'].split('@')[0] for z in worked}=={v for vs in selection.values() for v in vs}
write('s01-pilot-worked-case-designs.csv',worked)
q=[x for x in av if x['requirement_id'] in ids]
pstats=Counter(x['credit'] for x in source_rows)
full_only=[x for x in source_rows if x['credit']=='ELIGIBLE_FULL']
probes=read(r/'wp05-s01-extended-probes.csv')
result=dict(baseline=baseline,context_rows=len(context_rows),context_requirements=len(ids),context_groups=len({x['context_id'] for x in ctx}),context_criteria=len({x['criterion_id'] for x in q}),context_case_designs=len({(x['case_id'],x['case_version']) for x in q}),context_edges=len(q),points=len(points),point_edges=len(source_rows),point_full_edges=len(full_only),point_partial_pending_edges=len(source_rows)-len(full_only),points_with_context_full=scopes['with_context_full'],points_full_outside_context_only=scopes['outside_context_only'],full_points_outside_context_only=sorted({x['point_id'] for x in source_rows if x['context_full_available']=='NO'}),fixture_edges=len(graph_rows),worked_case_design_edges=len(worked),probe_counts=dict(Counter(x['classification'] for x in probes)),missing_future_refs=len(m)*len(future),future_edges=0,product_tests=0)
print(json.dumps(result,indent=2,ensure_ascii=False))
