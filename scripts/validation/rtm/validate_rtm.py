"""Independent output-side checks against pinned input tables and WP01 contract.
Not product test code; no repository write. WP04 final negative mutation suite remains separate.
Usage: python3 -B validate_rtm.py REPOSITORY OUTPUT_DIRECTORY
"""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

from pathlib import Path
from collections import Counter, defaultdict
import csv, hashlib, json, re, sys

root=Path(sys.argv[1]);out=Path(sys.argv[2]);d=root/"docs/requirements"
BASE="01141ad679a2f6f258f85cc2b6b86fd635d714d7"
def read(path):
    with path.open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f,strict=True);rows=list(reader)
        assert len(reader.fieldnames)==len(set(reader.fieldnames))
        assert all(None not in r and None not in r.values() for r in rows)
        return rows,reader.fieldnames
def tab(name):return read(d/name)[0]
def index(rows,*keys):
    m={tuple(r[k] for k in keys):r for r in rows};assert len(m)==len(rows)
    return m
def split(v):return set(filter(None,(s.strip() for s in v.split(";"))))
def check(name,condition):
    print(name+": "+("PASS" if condition else "FAIL"));assert condition,name
def rawhash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
M,mh=read(out/"requirements-traceability-matrix.csv")
E,eh=read(out/"requirements-traceability-relations.csv")
# Re-state fixed approved schema independently, not import generator.
check("Summary fixed 42-column contract"," ".join(mh)=="requirement_id requirement_version requirement_type title priority requirement_status approved_row_sha256 documentary_approval_ref approval_date scope_of_approval authoritative_source_ref source_point_count full_source_count partial_source_count pending_source_count criterion_count case_design_count criterion_case_relation_count planned_verification_methods module_ids scenario_ids capability_ids release_gate_ids target_phase_ids final_verification_phase_id verification_phase_ids dependency_ids decision_group_ids conditional_disposition raw_scope_links raw_dependencies scope_qualification design_ref adr_ref issue_ref implementation_ref verification_execution_ref evidence_ref product_owner_acceptance_ref execution_status lifecycle_trace_status baseline_commit")
check("Relation fixed 14-column contract"," ".join(eh)=="from_type from_id from_version relation_type to_type to_id to_version qualifier relation_status source_path source_row_key source_field authority_ref baseline_commit")
m=index(M,"requirement_id","requirement_version");e=index(E,*eh[:8])
check("Unique sorted exact output keys",len(m)==198 and list(m)==sorted(m) and list(e)==sorted(e) and len({(r["requirement_id"],r["requirement_version"]) for r in M})==198)
R={};source_path={}
for name in ("functional-requirements-catalogue.csv","non-functional-requirements-catalogue.csv"):
    for r in tab(name):
        k=(r["requirement_id"],r["version"]);assert k not in R;R[k]=r;source_path[k]="docs/requirements/"+name
A=index(tab("wp05-final-owner-acceptance-register.csv"),"requirement_id","version")
B=index(tab("wp05-backward-reconciliation.csv"),"requirement_id","current_version")
S=index(tab("wp05-source-association-review.csv"),"point_id","requirement_id","candidate_version")
I=index(tab("coverage-inventory.csv"),"point_id")
P=index(tab("wp05-source-point-review.csv"),"point_id")
C=index(tab("requirements-verification-criterion-register.csv"),"requirement_id","requirement_version","criterion_id")
V=index(tab("requirements-verification-case-catalogue.csv"),"case_id","case_version")
Q=index(tab("requirements-acceptance-verification-matrix.csv"),"requirement_id","requirement_version","criterion_id","case_id","case_version")
D=index(tab("wp05-open-decisions.csv"),"id")
H=index(tab("wp05-conditional-dispositions-retained.csv"),"requirement_id","version")
check("198 exact current keys match approvals and backward reconciliation",m.keys()==R.keys()==A.keys()==B.keys())
for k,row in m.items():
    orig=R[k];a=A[k]
    assert row["approved_row_sha256"]==a["approved_row_sha256"]==hashlib.sha256(json.dumps(orig,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    for x,y in (("requirement_type","type"),("title","title"),("priority","priority"),("requirement_status","status"),("authoritative_source_ref","source"),("raw_scope_links","scope_links"),("raw_dependencies","dependencies")):assert row[x]==orig[y],(k,x)
    for x,y in (("documentary_approval_ref","owner_acceptance_ref"),("approval_date","accepted_date"),("scope_of_approval","scope_of_approval")):assert row[x]==a[y],(k,x)
    assert row["requirement_status"]=="Approved" and row["documentary_approval_ref"]=="WP05-DA-001" and row["baseline_commit"]==BASE
    assert row["execution_status"]=="NOT_TESTED" and row["lifecycle_trace_status"]=="PLANNED"
    assert all(row[x]=="Not yet available" for x in ("design_ref","adr_ref","issue_ref","implementation_ref","verification_execution_ref","evidence_ref","product_owner_acceptance_ref"))
check("Exact approved metadata, raw source, scope and dependency fields; no false product proof",True)
sback=defaultdict(set);sfwd=defaultdict(set);sfull=defaultdict(set)
for (point,rid,ver),r in S.items():
    key=(rid,ver);assert key in m and (point,) in I
    assert r["candidate_extent"] in ("Full","Pending","Partial")
    assert r["final_documentary_approved_coverage"]==("ELIGIBLE_FULL" if r["candidate_extent"]=="Full" else "NOT_CREDITED")
    sback[key].add((point,r["candidate_extent"]));sfwd[point].add(key)
    if r["candidate_extent"]=="Full":sfull[point].add("@".join(key))
check("Bidirectional 1,147 source edges: 403 point keys and 198 current requirement keys",len(S)==1147 and sback.keys()==m.keys() and set(sfwd)=={x[0] for x in I} and len(I)==403)
for (point,),r in P.items():
    assert r["current_documentary_gap"]=="NONE" and r["final_documentary_approved_coverage"]=="APPROVED_FULL"
    assert sfull[point] and sfull[point]==split(r["final_approved_full_links"])
for k,row in m.items():
    count=Counter(ext for p,ext in sback[k])
    assert [int(row[x]) for x in ("source_point_count","full_source_count","partial_source_count","pending_source_count")]==[len(sback[k]),count["Full"],count["Partial"],count["Pending"]]
    assert {p+":"+ext for p,ext in sback[k]}==split(B[k]["current_source_points"])
check("403 exact Full point link sets and all per-row extents; no missing or duplicate coverage",True)
check("Extent totals 677 / 458 / 12",tuple(sum(int(r[x]) for r in M) for x in ("full_source_count","partial_source_count","pending_source_count"))==(677,458,12))
cb=defaultdict(set);qb=defaultdict(set);vq=defaultdict(set)
for k,row in C.items():
    assert R[k[:2]]["acceptance_criteria"][int(row["start_offset"]):int(row["end_offset"])]==row["criterion_excerpt"]
    cb[k[:2]].add(k[2])
for k,row in Q.items():
    assert k[:3] in C and k[3:] in V
    v=V[k[3:]];orig=R[k[:2]]
    assert row["verification_method"]==v["verification_method"] and row["verification_phase"]==v["responsible_phase"] and row["decision_refs"]==v["decision_refs"] and row["design_disposition"]==v["design_disposition"]
    assert row["priority"]==orig["priority"] and row["scope"]==orig["scope_links"]
    qb[k[:2]].add(k);vq[k[3:]].add(k[:3])
check("Verification 327 / 964 / 992 exact keys, excerpts, forward/backward joins; zero orphan",len(C)==327 and len(V)==964 and len(Q)==992 and {k[:3] for k in Q}==C.keys() and vq.keys()==V.keys() and cb.keys()==qb.keys()==m.keys())
# Independent phase and finite numeric range extractor, combined with original segment review.
def numeric(value):
    out=set()
    for a,b in re.findall(r"(\d{2})(?:\s*–\s*(?:AC-|M|S)?(\d{2}))?",value):
        out.update(range(int(a),int(b or a)+1))
    return out
def tokens(prefix,seg):
    v=set()
    for a,b in re.findall(re.escape(prefix)+r"(\d{2})(?:–(?:"+re.escape(prefix)+r")?(\d{2}))?",seg):
        v.update(f"{prefix}{i:02}" for i in range(int(a),int(b or a)+1))
    return v
def phases(value):return {f"PHASE-{i:02}" for i in numeric(value)}
# Explicit independently enumerated aliases from contract, detect each exact segment item.
aliases=[("CAP-AUDIT",{"automated audit engine","audit engine","shared audit engine"}),
("CAP-EVIDENCE",{"evidence & findings service","evidence & findings","evidence"}),
("CAP-EVALUATION",{"ai security evaluation","ai evaluation"}),
("CAP-ASSISTANT",{"ai audit assistant","audit assistant"}),
("CAP-FINANCE",{"financial risk engine","financial engine"}),
("CAP-API",{"rest api","local api","api"}),
("CAP-DASHBOARD",{"dashboard"})]
i_types={"IN_MODULE":"module","IN_SCENARIO":"scenario","USES_CAPABILITY":"capability","REFERENCES_GATE":"release_gate","TARGET_PHASE":"phase","FINAL_VERIFICATION_PHASE":"phase","PLANNED_VERIFICATION_PHASE":"phase","DEPENDS_ON_REQUIREMENT":"requirement","SUBJECT_TO_DECISION_GROUP":"decision_group","REFERENCES_GOVERNANCE_DECISION":"governance_decision","CONDITIONAL_SELECTION":"historical_disposition"}
dicts={"module":{f"M{i:02}" for i in range(1,8)},"scenario":{f"S{i:02}" for i in range(1,4)},"capability":{x[0] for x in aliases},"release_gate":{f"AC-{i:02}" for i in range(1,17)},"phase":{f"PHASE-{i:02}" for i in range(11)}}
by_from=defaultdict(list);by_to=defaultdict(list)
for key,r in e.items():
    t=r["relation_type"];f=(r["from_id"],r["from_version"]);dest=(r["to_id"],r["to_version"]);kind=r["to_type"];assert t in i_types and i_types[t]==kind
    assert r["from_type"]==("case_design" if t=="PLANNED_VERIFICATION_PHASE" else "requirement")
    assert f in (V if t=="PLANNED_VERIFICATION_PHASE" else R)
    if kind in dicts:assert dest[0] in dicts[kind] and dest[1]=="",(t,dest)
    elif kind=="requirement":assert dest in R and f!=dest
    elif kind=="decision_group":assert (dest[0],) in D and not dest[1] and D[(dest[0],)]["status"]=="OPEN"
    elif kind=="historical_disposition":assert dest in H and f[0]==dest[0]
    elif kind=="governance_decision":assert re.fullmatch(r"(D|DEC|RD|SM|WS-DEC|VSC-DEC)-\d{3}",dest[0]) and not dest[1]
    assert r["baseline_commit"]==BASE and r["authority_ref"]=="WP05-DA-001"
    assert r["relation_status"] in {"DOCUMENTARY_TRACED","PLANNED","CONDITIONAL_PENDING","REFERENCE_ONLY"}
    ps=r["source_path"].split(";");ks=r["source_row_key"].split(";");fs=r["source_field"].split(";")
    assert len(ps)==len(ks)==len(fs) and len(set(zip(ps,ks,fs)))==len(ps)
    for p,k,field in zip(ps,ks,fs):
        assert (root/p).is_file() and k and field
        if p.endswith(".csv"):
            name=Path(p).name
            check_table={"functional-requirements-catalogue.csv":(R,("requirement_id","version")),"non-functional-requirements-catalogue.csv":(R,("requirement_id","version")),"requirements-verification-case-catalogue.csv":(V,("case_id","case_version")),"wp05-backward-reconciliation.csv":(B,("requirement_id","current_version")),"wp05-open-decisions.csv":(D,("id",)),"wp05-conditional-dispositions-retained.csv":(H,("requirement_id","version")),"wp05-final-owner-acceptance-register.csv":(A,("requirement_id","version"))}
            table,cols=check_table[name];key0=tuple(k.split("@"));assert key0 in table
            assert set(field.split("/"))<=table[key0].keys()
            if "catalogue.csv" in name and name!="requirements-verification-case-catalogue.csv":assert source_path[key0]==p
        else:
            assert k in (root/p).read_text() or (p.endswith("development-roadmap.md") and k=="Phase 10")
    by_from[(r["from_type"],*f)].append(r);by_to[(kind,*dest)].append(r)
check("Typed endpoint namespaces and exact versions, paired provenance locators, no placeholder/lifecycle edge",True)

for k,r in R.items():
    row=m[k];links=by_from["requirement",*k]
    ids=lambda typ:{x["to_id"] for x in links if x["relation_type"]==typ}
    raw=r["scope_links"];label=raw.startswith("modules:")
    # Token extraction is independent from builder's full consumption and qualifiers.
    mod=tokens("M",raw);scn=tokens("S",raw);gate=tokens("AC-",raw)
    if "all modules" in raw.lower():mod=dicts["module"]
    if "all scenarios" in raw.lower() or "all modules and scenarios" in raw.lower():scn=dicts["scenario"]
    if label:
        phase_text=raw.split("target phases:",1)[1].split("; final verification:",1)[0]
        caps=set(re.findall(r"CAP-[A-Z]+",raw))
    else:
        phase_text=";".join(re.findall(r"(?:continuous )?phases? ([\d, –]+)",raw))
        items={part.strip().lower() for segment in raw.split(";") for part in re.split(r",|\band\b",segment)}
        caps={cap for cap,names in aliases if names & items}
    expected={"IN_MODULE":mod,"IN_SCENARIO":scn,"USES_CAPABILITY":caps,"REFERENCES_GATE":gate,"TARGET_PHASE":phases(phase_text),"FINAL_VERIFICATION_PHASE":{"PHASE-10"}}
    for t,values in expected.items():assert ids(t)==values,(k,t,ids(t),values,raw)
    for field,t in (("module_ids","IN_MODULE"),("scenario_ids","IN_SCENARIO"),("capability_ids","USES_CAPABILITY"),("release_gate_ids","REFERENCES_GATE"),("target_phase_ids","TARGET_PHASE"),("final_verification_phase_id","FINAL_VERIFICATION_PHASE"),("dependency_ids","DEPENDS_ON_REQUIREMENT"),("decision_group_ids","SUBJECT_TO_DECISION_GROUP")):
        assert split(row[field])==ids(t),(k,field)
        assert row[field]==";".join(sorted(ids(t)))
    dep=set(re.findall(r"(?<![A-Z0-9-])(?:FR|NFR|SEC|DAT|CON)-\d{3}(?![A-Z0-9-])",r["dependencies"]))
    assert ids("DEPENDS_ON_REQUIREMENT")==dep
    assert ids("SUBJECT_TO_DECISION_GROUP")==split(B[k]["current_decision_refs"])
    assert ids("REFERENCES_GOVERNANCE_DECISION")==set(re.findall(r"(?<![\w-])(?:D-\d{3}|RD-\d{3}|DEC-\d{3}|SM-\d{3}|WS-DEC-\d{3}|VSC-DEC-\d{3})(?![\w-])",r["dependencies"]))
    # Exact expected qualifier/status for scope and phases, including explicit all/ranges/conditional.
    for l in links:
        t=l["relation_type"];v=l["to_id"];q=l["qualifier"];status=l["relation_status"]
        if t=="IN_MODULE":assert q==("EXPLICIT_ALL" if "all modules" in raw.lower() else "EXPLICIT") and status=="DOCUMENTARY_TRACED"
        elif t=="IN_SCENARIO":
            want="CONDITIONAL" if raw.startswith("M02 M06; S02 and conditional S01;") and v=="S01" else "EXPLICIT_ALL" if ("all scenarios" in raw.lower() or "all modules and scenarios" in raw.lower()) else "EXPLICIT"
            assert q==want and status==("CONDITIONAL_PENDING" if want=="CONDITIONAL" else "DOCUMENTARY_TRACED"),(k,l)
        elif t=="USES_CAPABILITY":assert q==("SHARED_EXPLICIT" if "Shared Audit Engine" in raw and v=="CAP-AUDIT" else "EXPLICIT") and status=="DOCUMENTARY_TRACED"
        elif t=="REFERENCES_GATE":
            assert q==("RELATED_NO_ADDITIONAL_THRESHOLD" if "no additional AC-14 threshold" in raw else "RELATED_REFERENCE_NOT_COVERAGE" if " related" in raw else "DIRECT_REFERENCE_NOT_COVERAGE") and status=="REFERENCE_ONLY"
        elif t=="TARGET_PHASE":assert q==("CONTINUOUS_EXPLICIT_RANGE" if "continuous phases " in raw else "EXPLICIT") and status=="PLANNED"
        elif t=="FINAL_VERIFICATION_PHASE":assert q==("EXPLICIT_FINAL" if re.search(r"final(?: verification:)?.*10",raw) else "APPROVED_FINAL_RULE") and status=="PLANNED"
        elif t=="SUBJECT_TO_DECISION_GROUP":assert q=="OPEN" and status=="CONDITIONAL_PENDING"
        elif t=="DEPENDS_ON_REQUIREMENT":assert q=="EXPLICIT_REQUIREMENT_REFERENCE_NOT_RUNTIME_ORDER" and status=="DOCUMENTARY_TRACED"
        elif t=="REFERENCES_GOVERNANCE_DECISION":assert status==("CONDITIONAL_PENDING" if v in ("D-006","D-007") else "REFERENCE_ONLY")
    if k[0] in {"NFR-006","NFR-007","NFR-011","NFR-012","SEC-003","CON-020"}:
        assert not row["target_phase_ids"] and "CONTINUOUS_NO_NUMERIC_TARGET" in row["scope_qualification"]
    ck={q[3:] for q in qb[k]}
    assert int(row["criterion_count"])==len(cb[k]) and int(row["case_design_count"])==len(ck) and int(row["criterion_case_relation_count"])==len(qb[k])
    assert split(row["planned_verification_methods"])=={V[x]["verification_method"] for x in ck}
    assert split(row["verification_phase_ids"])==set().union(*(phases(V[x]["responsible_phase"]) for x in ck))
    assert split(B[k]["current_criteria"])==cb[k] and split(B[k]["current_case_relations"])=={q[2]+"→"+q[3]+"@"+q[4] for q in qb[k]}
    assert split(B[k]["current_decision_refs"])==set().union(*(split(V[x]["decision_refs"]) for x in ck))
    hist=(k[0],B[k]["prior_review_version"])
    bridge=[l for l in links if l["relation_type"]=="CONDITIONAL_SELECTION"]
    if hist in H:
        assert len(bridge)==1 and (bridge[0]["to_id"],bridge[0]["to_version"])==hist and bridge[0]["qualifier"]==row["conditional_disposition"]==H[hist]["final_owner_disposition"]
        assert bridge[0]["relation_status"]=="CONDITIONAL_PENDING"
    else:assert not bridge and not row["conditional_disposition"]
check("All 198 scope/phase/dependency/decision projections independently reconciled; exact qualifiers, counts, methods and conditional version endpoints",True)
for k,v in V.items():
    es=by_from["case_design",*k];assert all(x["relation_type"]=="PLANNED_VERIFICATION_PHASE" and x["qualifier"]=="EXPLICIT_CASE_PHASE" and x["relation_status"]=="PLANNED" for x in es)
    assert {x["to_id"] for x in es}==phases(v["responsible_phase"])
check("All 964 case-specific planned phase sets exact, no injected Phase 10",True)
# Validate inverse traversability without materialising a duplicate reverse register.
check("All 24 decision groups have truthful inverse links",len(D)==24 and all(by_to["decision_group",k[0],""] and D[k]["status"]=="OPEN" for k in D))
def relation_count(t):return sum(r["relation_type"]==t for r in E)
dep_graph={k:{(r["to_id"],r["to_version"]) for r in by_from["requirement",*k] if r["relation_type"]=="DEPENDS_ON_REQUIREMENT"} for k in R}
def cycle(k):
    todo=list(dep_graph[k]);seen=set()
    while todo:
        n=todo.pop()
        if n==k:return True
        if n not in seen:seen.add(n);todo+=list(dep_graph[n])
    return False
check("920 directed dependency pairs, no cycles/self-links",relation_count("DEPENDS_ON_REQUIREMENT")==920 and not any(cycle(k) for k in R))
check("13 conditional/protocol edges, 11 historical version bridges, two unchanged Should protocols",relation_count("CONDITIONAL_SELECTION")==13 and sum(r["from_version"]!=r["to_version"] for r in E if r["relation_type"]=="CONDITIONAL_SELECTION")==11 and {r["from_id"] for r in E if r["relation_type"]=="CONDITIONAL_SELECTION" and r["from_version"]==r["to_version"]}=={"NFR-010","NFR-013"})
check("No duplicates of canonical source/criterion/case relations",set(x["relation_type"] for x in E)==set(i_types))
res=read(out/"evidence/scope-residual-register.csv")[0]
led=index(read(out/"evidence/scope-normalisation-ledger.csv")[0],"requirement_id","requirement_version")
check("Scope ledger matches all current raw scope and qualifiers; residual scope distinctions explicitly retained",led.keys()==m.keys() and all(led[k]["raw_scope_links"]==m[k]["raw_scope_links"] and led[k]["qualification"]==m[k]["scope_qualification"] for k in m) and {(r["requirement_id"],r["phrase"].split(" eligible Full")[0]) for r in res if r["classification"]=="SOURCE_SCOPE_DISTINCTION"}=={("DAT-009","CAP-EVIDENCE/history"),("FR-118","SCN-S03/assessment"),("FR-118","SCN-S03/oversight")})
print("Totals", {field:sum(int(r[field]) for r in M) for field in ("source_point_count","full_source_count","partial_source_count","pending_source_count","criterion_count","case_design_count","criterion_case_relation_count")})
print("Relations",len(E),dict(sorted(Counter(r["relation_type"] for r in E).items())))
print("Summary SHA-256",rawhash(out/"requirements-traceability-matrix.csv"))
print("Relations SHA-256",rawhash(out/"requirements-traceability-relations.csv"))
print("PASS: WP02 output-side verification; run the complementary WP04 checker and mutation suite separately.")
