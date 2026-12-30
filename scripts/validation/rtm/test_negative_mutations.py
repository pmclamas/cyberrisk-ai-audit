"""Adverse documentary tests. Fresh isolated copies per mutation.
Usage: python3 -B test_negative_mutations.py BASELINE RTM PILOT WP02_VALIDATOR FINAL_VALIDATOR REPORT_CSV
Reject only semantic AssertionError (not a missing file/crash). No product tests.
"""
import csv,sys,subprocess,tempfile,shutil,json
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions must be enabled')
R,O,P,old,new,report=[Path(x).resolve() for x in sys.argv[1:]]
manifest=json.loads((O/'rtm-baseline-manifest.json').read_text())
inputs=[x['path'] for x in manifest['files']]+['docs/requirements/examples/s01-mfa.json']
assert len(inputs)==43 and len(set(inputs))==43
rtm_files=['requirements-traceability-matrix.csv','requirements-traceability-relations.csv','rtm-baseline-manifest.json','evidence/scope-normalisation-ledger.csv','evidence/scope-residual-register.csv']
pilot_files=['s01-pilot-context-trace.csv','s01-pilot-source-trace.csv','s01-pilot-fixture-trace.csv','s01-pilot-worked-case-designs.csv']
def copy_selected(source,target,paths):
    for name in paths:
        rel=Path(name)
        assert not rel.is_absolute() and '..' not in rel.parts
        dest=target/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source/rel,dest)
def mutate(p,pred,action):
    with p.open(encoding='utf-8',newline='') as f:
        rd=csv.DictReader(f); rows=list(rd); fields=rd.fieldnames
    i=next(i for i,x in enumerate(rows) if pred(x)); before=rows[i].copy()
    desc=action(rows,i)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
    return str(before),str(desc)
def setf(f,v):
    def act(a,i):
        before=a[i][f];assert before!=v; a[i][f]=v;return f+': '+before+' -> '+v
    return act
def dup(a,i):a.insert(i+1,a[i].copy());return 'duplicate exact row'
def omit(a,i):a.pop(i);return 'remove exact row'
def pred(f,v):return lambda x:x[f]==v
def anyrow(x):return True
m='requirements-traceability-matrix.csv'; e='requirements-traceability-relations.csv'; d='docs/requirements/'
tests=[
('N01','duplicate requirement','o',m,anyrow,dup,'WP02'),
('N02','stale requirement version','o',m,anyrow,setf('requirement_version','0.0-stale'),'WP02'),
('N03','orphan dependency endpoint','o',e,pred('relation_type','DEPENDS_ON_REQUIREMENT'),setf('to_id','FR-999'),'WP02'),
('N04','credit Partial association','r',d+'wp05-source-association-review.csv',pred('candidate_extent','Partial'),setf('final_documentary_approved_coverage','ELIGIBLE_FULL'),'WP02'),
('N05','credit Pending trace-only association','r',d+'wp05-source-association-review.csv',pred('candidate_extent','Pending'),setf('final_documentary_approved_coverage','ELIGIBLE_FULL'),'WP02'),
('N06','current gap overruled','r',d+'wp05-source-point-review.csv',anyrow,setf('current_documentary_gap','OPEN'),'WP02'),
('N07','wrong endpoint namespace','o',e,pred('relation_type','IN_MODULE'),setf('to_type','milestone'),'WP02'),
('N08','conditional option selected','o',e,pred('relation_type','CONDITIONAL_SELECTION'),setf('relation_status','DOCUMENTARY_TRACED'),'WP02'),
('N09','invent product PASS','o',m,anyrow,setf('execution_status','PASS'),'WP02'),
('N10','corrupt verification count','o',m,anyrow,setf('case_design_count','9999'),'WP02'),
('N11','wrong nonexistent provenance locator','o',e,pred('relation_type','IN_MODULE'),setf('source_row_key','FR-999@0.0'),'WP02'),
('N12','valid but unrelated provenance locator','o',e,lambda x:x['relation_type']=='IN_MODULE' and x['from_id']=='CON-001',setf('source_row_key','CON-002@0.2-wp05-e1-candidate'),'FINAL'),
('N13','remove governance decision edge','o',e,pred('relation_type','REFERENCES_GOVERNANCE_DECISION'),omit,'FINAL'),
('N14','unsupported case execution','r',d+'requirements-verification-case-catalogue.csv',anyrow,setf('execution_status','PASS'),'FINAL'),
('N15','corrupt ledger edge count','o','evidence/scope-normalisation-ledger.csv',anyrow,setf('typed_scope_edges','999'),'FINAL'),
('N16','invent future product reference','o',m,anyrow,setf('implementation_ref','fictional-commit'),'WP02'),
('N17','duplicate supplemental edge','o',e,anyrow,dup,'WP02'),
('N18','stale criterion-case edge version','r',d+'requirements-acceptance-verification-matrix.csv',anyrow,setf('case_version','0.0-stale'),'WP02'),
('N19','scope expansion treated as S01 credit','p','s01-pilot-context-trace.csv',lambda x:x['requirement_ref'].startswith('FR-075@'),setf('s01_scope_boundary','S01_CREDIT'),'FINAL'),
('N20','pilot Partial reclassified Full','p','s01-pilot-source-trace.csv',pred('extent','Partial'),setf('credit','ELIGIBLE_FULL'),'FINAL'),
('N21','pilot case falsely executed','p','s01-pilot-worked-case-designs.csv',anyrow,setf('product_execution','PASS'),'FINAL'),
('N22','alternative branch misclassified','p','s01-pilot-fixture-trace.csv',pred('branch','alternative'),setf('branch','main'),'FINAL'),
('N23','sample treated as product evidence','p','s01-pilot-fixture-trace.csv',anyrow,setf('classification','PRODUCT_EVIDENCE'),'FINAL'),
('N24','remove case phase relationship','o',e,pred('relation_type','PLANNED_VERIFICATION_PHASE'),omit,'WP02'),
('N25','wrong existing governance qualifier','o',e,pred('to_id','D-006'),setf('qualifier','Approved and selected'),'FINAL'),
]
def run(path,paths):
    cmd=[sys.executable,'-B',str(path),str(paths['r']),str(paths['o'])]
    if path==new:cmd.append(str(paths['p']))
    x=subprocess.run(cmd,capture_output=True,text=True)
    # A semantic AssertionError is expected; unexpected exceptions are not a successful challenge.
    if x.returncode==0:return 'ACCEPTED',''
    if 'AssertionError' not in x.stderr:return 'ERROR',x.stderr[-1000:]
    lines=[y.strip() for y in x.stderr.splitlines() if y.strip()]
    return 'REJECTED', ' | '.join(lines[-3:])[:1000]
rows=[]
for tid,desc,where,name,pred0,action,expected in tests:
    with tempfile.TemporaryDirectory(prefix='rtm-negative-') as tmp:
        t=Path(tmp); paths={'r':t/'baseline','o':t/'rtm','p':t/'pilot'}
        for i,p,names in [('r',R,inputs),('o',O,rtm_files),('p',P,pilot_files)]: copy_selected(p,paths[i],names)
        before,mutation=mutate(paths[where]/name,pred0,action)
        a,ar=run(old,paths);b,br=run(new,paths)
        passed=(a=='REJECTED' if expected=='WP02' else b=='REJECTED') and 'ERROR' not in (a,b)
        rows.append(dict(test_id=tid,challenge=desc,mutated_file=name,mutation=mutation,wp02_result=a,final_supplement_result=b,expected_detector=expected,challenge_status='PASS' if passed else 'FAIL',wp02_diagnostic=ar,final_diagnostic=br))
        print(tid,desc,a,b,'PASS' if passed else 'FAIL',flush=True)
with report.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n'); w.writeheader();w.writerows(rows)
assert all(x['challenge_status']=='PASS' for x in rows)
print('All',len(rows),'negative challenges rejected by expected semantic detector.')
