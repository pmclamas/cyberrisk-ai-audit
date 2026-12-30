"""Deterministic documentary projection of the approved WP01 contract.
No application implementation; never writes to the pinned inputs.
Usage: python3 -B build_rtm.py REPOSITORY MANIFEST OUTPUT_DIRECTORY
"""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

from pathlib import Path
from collections import defaultdict, Counter
import csv, hashlib, json, re, sys

BASE = "01141ad679a2f6f258f85cc2b6b86fd635d714d7"
REQ = "docs/requirements/"
CHARTER = "docs/governance/master-project-charter.md"
ROADMAP = "docs/governance/development-roadmap.md"
SOURCE = REQ+"source-mapping-review.md"
ENV = "docs/development/environment-baseline.md"
QR = REQ+"requirements-quality-review-report.md"
APPROVAL = "WP05-DA-001"
REL = """from_type,from_id,from_version,relation_type,to_type,to_id,to_version,qualifier,relation_status,source_path,source_row_key,source_field,authority_ref,baseline_commit""".split(",")
MATRIX = """requirement_id,requirement_version,requirement_type,title,priority,requirement_status,approved_row_sha256,documentary_approval_ref,approval_date,scope_of_approval,authoritative_source_ref,source_point_count,full_source_count,partial_source_count,pending_source_count,criterion_count,case_design_count,criterion_case_relation_count,planned_verification_methods,module_ids,scenario_ids,capability_ids,release_gate_ids,target_phase_ids,final_verification_phase_id,verification_phase_ids,dependency_ids,decision_group_ids,conditional_disposition,raw_scope_links,raw_dependencies,scope_qualification,design_ref,adr_ref,issue_ref,implementation_ref,verification_execution_ref,evidence_ref,product_owner_acceptance_ref,execution_status,lifecycle_trace_status,baseline_commit""".split(",")
IDS = {
    "module": {f"M{i:02}" for i in range(1,8)},
    "scenario": {f"S{i:02}" for i in range(1,4)},
    "capability": {"CAP-AUDIT","CAP-EVIDENCE","CAP-EVALUATION","CAP-ASSISTANT","CAP-FINANCE","CAP-API","CAP-DASHBOARD"},
    "release_gate": {f"AC-{i:02}" for i in range(1,17)},
    "phase": {f"PHASE-{i:02}" for i in range(11)}
}
ALIASES = {
    "automated audit engine":"CAP-AUDIT", "audit engine":"CAP-AUDIT",
    "evidence & findings service":"CAP-EVIDENCE", "evidence & findings":"CAP-EVIDENCE", "evidence":"CAP-EVIDENCE",
    "ai security evaluation":"CAP-EVALUATION","ai evaluation":"CAP-EVALUATION",
    "ai audit assistant":"CAP-ASSISTANT","audit assistant":"CAP-ASSISTANT",
    "financial risk engine":"CAP-FINANCE","financial engine":"CAP-FINANCE",
    "rest api":"CAP-API","local api":"CAP-API","api":"CAP-API","dashboard":"CAP-DASHBOARD"
}
CONTEXT = {"ai", "reporting", "ucf", "shared platform", "local platform", "shared local platform", "engineering deliverable", "engineering deliverables"}
REQ_ID = r"(?<![A-Z0-9-])(?:FR|NFR|SEC|DAT|CON)-\d{3}(?![A-Z0-9-])"
GOV_ID = r"(?<![\w-])(?:D-\d{3}|RD-\d{3}|DEC-\d{3}|SM-\d{3}|WS-DEC-\d{3}|VSC-DEC-\d{3})(?![\w-])"
GROUP_ID = r"(?<![\w-])[A-D]-P\d{2}(?![\w-])"
SCOPE_RE = r"modules:(.*?); scenarios:(.*?); capabilities:(.*?); gates:(.*?); target phases:(.*?); final verification:(.*)"
SCOPE_TYPES = {"module":"IN_MODULE","scenario":"IN_SCENARIO","capability":"USES_CAPABILITY","release_gate":"REFERENCES_GATE","phase":"TARGET_PHASE"}
def split(text): return [v.strip() for v in text.split(";") if v.strip()]
def display(items): return ";".join(sorted(set(items)))
def sha256(b): return hashlib.sha256(b).hexdigest()
def digest(r):return sha256(json.dumps(r,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode())
def lk(*values): return "@".join(values)
def load(root,path):
    with (root/path).open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f,strict=True); rows=list(reader)
        assert len(reader.fieldnames)==len(set(reader.fieldnames)),path
        assert all(None not in r and None not in r.values() for r in rows),path
        return rows
def keyed(rows,*fields):
    d={tuple(r[f] for f in fields):r for r in rows}
    assert len(d)==len(rows),fields
    return d
def write(path, fields, rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");w.writeheader();w.writerows(rows)

def expand_tokens(text,prefix,allowed):
    # Fully consume segment (including comma, semicolon or whitespace separators).
    # Prefix may be absent only on the second endpoint of an explicit range.
    # Otherwise every number is typed, validated and preserved as two digits.
    token=rf"{re.escape(prefix)}(\d{{2}})(?:[–-](?:{re.escape(prefix)})?(\d{{2}}))?"
    matches=list(re.finditer(token,text))
    assert matches and not re.sub(r"[\s,;]+","",re.sub(token,"",text)),text
    out=[]
    for m in matches:
        a=int(m[1]);b=int(m[2] or m[1]);assert a<=b,text
        expanded=[f"{prefix}{i:02}" for i in range(a,b+1)]
        assert set(expanded)<=allowed,(text,expanded)
        out.extend(expanded)
    assert len(out)==len(set(out)),text
    return sorted(out)

def phase_ids(text):
    return ["PHASE-"+x for x in expand_tokens(text,"",{f"{i:02}" for i in range(11)})]

def scope(raw):
    """Return exact typed edges, qualifiers and residuals. Fail closed on new grammar."""
    edges=set(); notes=[]; residual=[]; final=False; inferred=False; phase_cont=False
    def add(kind,ids,qual="EXPLICIT"):
        assert set(ids)<=IDS[kind],(kind,ids)
        edges.update((SCOPE_TYPES[kind],i,qual) for i in ids)
    def note(reason,phrase):
        notes.append(f"{reason}: {phrase}")
        residual.append((reason,phrase))
    def explicit(kind,v,prefix,qual="EXPLICIT"):
        add(kind,expand_tokens(v,prefix,IDS[kind]),qual)
    def caps(v):
        # Only exact aliases in a complete comma/and-separated scope segment.
        for item in re.split(r",\s*|\s+and\s+",v):
            item=item.strip(); norm=item.lower()
            if norm in CONTEXT:note("CONTEXT_ONLY",item);continue
            if norm=="shared audit engine":add("capability",["CAP-AUDIT"],"SHARED_EXPLICIT");note("SHARED_CAPABILITY",item);continue
            assert norm in ALIASES,("unrecognised scope phrase",item)
            add("capability",[ALIASES[norm]])
    labelled=re.fullmatch(SCOPE_RE,raw)
    if labelled:
        m,s,c,g,p,f=labelled.groups()
        if m=="none (shared interface)":note("NO_DIRECT_MODULE",m)
        else:explicit("module",m,"M")
        if s=="shared":note("SHARED_SCENARIO_CONTEXT",s)
        else:explicit("scenario",s,"S")
        if c=="none direct":note("NO_DIRECT_CAPABILITY",c)
        else:add("capability",c.split(","))
        if g=="indirect via linked requirements":note("INDIRECT_GATE_CONTEXT",g)
        else:explicit("release_gate",g,"AC-","DIRECT_REFERENCE_NOT_COVERAGE")
        add("phase",phase_ids(p));assert f=="10";final=True
    else:
        for seg in raw.split("; "):
            low=seg.lower()
            if low=="all modules and scenarios":
                add("module",IDS["module"],"EXPLICIT_ALL");add("scenario",IDS["scenario"],"EXPLICIT_ALL")
            elif low=="all modules": add("module",IDS["module"],"EXPLICIT_ALL")
            elif low=="all scenarios": add("scenario",IDS["scenario"],"EXPLICIT_ALL")
            elif re.match(r"^M\d{2}",seg):explicit("module",seg,"M")
            elif seg=="S02 and conditional S01":
                add("scenario",["S02"]);add("scenario",["S01"],"CONDITIONAL");note("CONDITIONAL_SCENARIO",seg)
            elif seg=="S02, S03 and cross-scenario KPI cases":
                add("scenario",["S02","S03"]);note("CROSS_SCENARIO_CONTEXT","cross-scenario KPI cases")
            elif seg=="S03 and shared human decision flow":
                add("scenario",["S03"]);note("SHARED_SCENARIO_CONTEXT","shared human decision flow")
            elif re.match(r"^S\d{2}",seg):explicit("scenario",seg,"S")
            elif seg=="AC-14 related, no additional AC-14 threshold":
                add("release_gate",["AC-14"],"RELATED_NO_ADDITIONAL_THRESHOLD");note("GATE_QUALIFIER",seg)
            elif re.match(r"^AC-\d{2}",seg):
                if seg.endswith(" related"):
                    explicit("release_gate",seg.removesuffix(" related"),"AC-","RELATED_REFERENCE_NOT_COVERAGE");note("GATE_QUALIFIER",seg)
                else:explicit("release_gate",seg,"AC-","DIRECT_REFERENCE_NOT_COVERAGE")
            elif low=="continuous":
                phase_cont=True;note("CONTINUOUS_NO_NUMERIC_TARGET",seg)
            elif low.startswith("continuous phases "):
                add("phase",phase_ids(seg[18:]),"CONTINUOUS_EXPLICIT_RANGE")
                note("CONTINUOUS_EXPLICIT_RANGE",seg)
            elif re.match(r"^phases? ",seg):
                add("phase",phase_ids(re.sub(r"^phases? ","",seg)))
            elif seg=="final 10":final=True
            else:caps(seg)
    if not final:
        assert any(t=="TARGET_PHASE" and i=="PHASE-10" for t,i,q in edges),raw
        inferred=True;note("FINAL_PHASE_APPROVED_RULE","Phase 10; explicit target includes 10, no separate final label")
    if phase_cont: assert not any(t=="TARGET_PHASE" for t,i,q in edges),raw
    else:assert any(t=="TARGET_PHASE" for t,i,q in edges),raw
    if not any(t=="IN_MODULE" for t,i,q in edges):note("MODULE_NOT_EXPLICIT","No typed module assigned by scope_links")
    if not any(t=="IN_SCENARIO" for t,i,q in edges):note("SCENARIO_NOT_EXPLICIT","No distinct scenario membership assigned by scope_links")
    if not any(t=="USES_CAPABILITY" for t,i,q in edges):note("CAPABILITY_NOT_EXPLICIT","No named capability assigned by scope_links")
    if not any(t=="REFERENCES_GATE" for t,i,q in edges):note("GATE_NOT_EXPLICIT","No direct/related gate assigned by scope_links")
    return sorted(edges),notes,residual,inferred

def build(root,manifest,out):
    data=json.loads(manifest.read_text())
    assert data["commit"]==BASE and len(data["files"])==42
    pinned={f["path"] for f in data["files"]}
    for f in data["files"]:
        b=(root/f["path"]).read_bytes()
        assert sha256(b)==f["sha256"]
        assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==f["git_blob_sha"]==f["remote_blob_sha"]
    def read(name): return load(root,REQ+name)
    cat_paths=[REQ+"functional-requirements-catalogue.csv",REQ+"non-functional-requirements-catalogue.csv"]
    cats={}; cat_source={}
    for path in cat_paths:
        for r in load(root,path):
            key=(r["requirement_id"],r["version"]);assert key not in cats
            cats[key]=r;cat_source[key]=path
    by_id={k[0]:k for k in cats};assert len(by_id)==len(cats)==198
    ap=keyed(read("wp05-final-owner-acceptance-register.csv"),"requirement_id","version")
    back=keyed(read("wp05-backward-reconciliation.csv"),"requirement_id","current_version")
    assert ap.keys()==back.keys()==cats.keys()
    source=keyed(read("wp05-source-association-review.csv"),"point_id","requirement_id","candidate_version")
    points=keyed(read("coverage-inventory.csv"),"point_id")
    point_review=keyed(read("wp05-source-point-review.csv"),"point_id")
    criterion=keyed(read("requirements-verification-criterion-register.csv"),"requirement_id","requirement_version","criterion_id")
    cases=keyed(read("requirements-verification-case-catalogue.csv"),"case_id","case_version")
    matrix=keyed(read("requirements-acceptance-verification-matrix.csv"),"requirement_id","requirement_version","criterion_id","case_id","case_version")
    decisions=keyed(read("wp05-open-decisions.csv"),"id")
    conditional=keyed(read("wp05-conditional-dispositions-retained.csv"),"requirement_id","version")
    assert len(points)==len(point_review)==403 and points.keys()==point_review.keys()
    assert len(source)==1147 and len(criterion)==327 and len(cases)==964 and len(matrix)==992 and len(decisions)==24 and len(conditional)==13
    # Dictionaries checked against pinned primary records, not just hardcoded endpoints.
    charter=(root/CHARTER).read_text()
    assert set(re.findall(r"^\| (M\d{2}) \|",charter,re.M))==IDS["module"]
    assert set(re.findall(r"^### (S\d{2}) —",charter,re.M))==IDS["scenario"]
    assert set(re.findall(r"^\| (AC-\d{2}) \|",charter,re.M))==IDS["release_gate"]
    assert set(re.findall(r"^\| (CAP-[A-Z]+) \|",(root/SOURCE).read_text(),re.M))==IDS["capability"]
    roadmap=(root/ROADMAP).read_text()
    assert {"PHASE-"+x for x in re.findall(r"^\| (\d{2}) \|",roadmap,re.M)}==IDS["phase"]

    # Explicit governance decision key/status from authoritative rows/section.
    gov={}
    for line in charter.splitlines():
        m=re.fullmatch(r"\| ((?:D|DEC|RD)-\d{3}) \| (.*?) \| (.*?) \|",line)
        if m:
            assert m[1] not in gov;gov[m[1]]=(CHARTER,m[1],"decision disposition",m[3])
    text=(root/SOURCE).read_text()
    assert re.search(r"^\| SM-002 \|",text,re.M) and "approved the minimum-100 interpretation and the proposed dispositions SM-002–006" in text
    gov["SM-002"]=(SOURCE,"SM-002","Owner decision authority and disposition","Owner approved disposition 2026-12-21; transversal S02/S03; no fourth scenario")
    env=(root/ENV).read_text()
    for k in ("WS-DEC-001","VSC-DEC-001"):
        assert re.search(r"^## .*"+k+r"$",env,re.M)
        assert k in (root/(REQ+"baseline-reconciliation-register.md")).read_text()
        gov[k]=(ENV,k,"decision section","Approved workspace/editor decision; formal ADR remains pending (REQ-BASE-001)")
    edges={}; locs=defaultdict(set); residual=[]; summary=[]; scope_ledger=[]
    def edge(ft,fk,rt,tt,tk,qual,status,provenance,authority):
        f_id,f_ver=fk;t_id,t_ver=tk
        identity=(ft,f_id,f_ver,rt,tt,t_id,t_ver,qual)
        # Provenance lists are parallel; repeat locators when supporting independent source fields.
        for path,key,field in provenance:
            assert path in pinned,(path,rt)
            assert all(";" not in v and v for v in (path,key,field))
            locs[identity].add((path,key,field))
        if identity in edges: assert edges[identity]==(status,authority),identity
        edges[identity]=(status,authority)
    sby=defaultdict(list); cby=defaultdict(set); eby=defaultdict(list); full_by_point=defaultdict(set)
    for (p,rid,ver),r in source.items():
        key=(rid,ver);assert key in cats and (p,) in points
        ext=r["candidate_extent"]
        assert ext in ("Full","Partial","Pending")
        assert r["final_documentary_approved_coverage"]==("ELIGIBLE_FULL" if ext=="Full" else "NOT_CREDITED")
        assert r["final_owner_acceptance_ref"]==APPROVAL
        if ext=="Full":full_by_point[p].add(lk(*key))
        sby[key].append((p,ext))
    for (p,),r in point_review.items():
        assert r["current_documentary_gap"]=="NONE" and r["final_documentary_approved_coverage"]=="APPROVED_FULL"
        assert full_by_point[p]==set(split(r["final_approved_full_links"])) and full_by_point[p]
    for k,r in criterion.items():assert k[:2] in cats;cby[k[:2]].add(k[2])
    for k,r in matrix.items():
        assert k[:3] in criterion and k[3:] in cases
        eby[k[:2]].append(k)
    for k,c in sorted(cases.items()):
        assert c["execution_status"]=="NOT_TESTED"
        for phase in phase_ids(c["responsible_phase"]):
            edge("case_design",k,"PLANNED_VERIFICATION_PHASE","phase",(phase,""),"EXPLICIT_CASE_PHASE","PLANNED",[(REQ+"requirements-verification-case-catalogue.csv",lk(*k),"responsible_phase")],APPROVAL)
    for k,r in sorted(cats.items()):
        rid,ver=k;a=ap[k];b=back[k];p=cat_source[k]
        assert a["approved_row_sha256"]==digest(r) and a["approved_status"]==r["status"]=="Approved" and a["owner_acceptance_ref"]==APPROVAL
        assert r["implementation_refs"]==r["verification_refs"]=="Not yet available"
        assert cby[k] and eby[k] and sby[k]
        assert len(sby[k])==len({v[0] for v in sby[k]})
        typed,notes,rs,inferred=scope(r["scope_links"])
        byrel=defaultdict(set)
        for t,i,q in typed:
            kind=next(kind for kind,rt in SCOPE_TYPES.items() if t==rt)
            byrel[t].add(i)
            status="CONDITIONAL_PENDING" if q=="CONDITIONAL" else "REFERENCE_ONLY" if kind=="release_gate" else "PLANNED" if kind=="phase" else "DOCUMENTARY_TRACED"
            edge("requirement",k,t,kind,(i,""),q,status,[(p,lk(*k),"scope_links")],APPROVAL)
        # Approved source-point coverage and planned explicit scope are different layers.
        # Expose Full supporting links outside explicit scope; never create a new scope edge.
        for point,extent in sorted(sby[k]):
            if extent!="Full":continue
            group=point.split("/",1)[0]
            target=None
            if group.startswith("CAP-"):target=("USES_CAPABILITY",group)
            elif group.startswith("MOD-"):target=("IN_MODULE",group.removeprefix("MOD-"))
            elif group.startswith("SCN-"):target=("IN_SCENARIO",group.removeprefix("SCN-"))
            elif group.startswith("AC-"):target=("REFERENCES_GATE",group)
            if target and target[1] not in byrel[target[0]]:
                phrase=f"{point} eligible Full source association; {target[1]} not explicitly assigned in scope_links"
                notes.append("SOURCE_SCOPE_DISTINCTION: "+phrase)
                residual.append(dict(requirement_id=rid,requirement_version=ver,classification="SOURCE_SCOPE_DISTINCTION",phrase=phrase,disposition="OWNER_REVIEW_RETAIN_SOURCE_CREDIT_DO_NOT_INFER_SCOPE"))
        final_prov=[(p,lk(*k),"scope_links")]
        if inferred:final_prov += [(QR,"Reproduce the current approved documentary projection","target_phase Phase 10"),(ROADMAP,"Phase 10","milestone M10")]
        edge("requirement",k,"FINAL_VERIFICATION_PHASE","phase",("PHASE-10",""),"APPROVED_FINAL_RULE" if inferred else "EXPLICIT_FINAL","PLANNED",final_prov,APPROVAL)
        for reason,phrase in rs:residual.append(dict(requirement_id=rid,requirement_version=ver,classification=reason,phrase=phrase,disposition="RETAIN_AS_WRITTEN_NO_ADDITIONAL_SCOPE_EDGE"))
        # Explicit cross-cutting dependency references only; exact approved endpoint key.
        deps=set(re.findall(REQ_ID,r["dependencies"]))
        for dep in sorted(deps):
            assert dep in by_id and dep!=rid
            edge("requirement",k,"DEPENDS_ON_REQUIREMENT","requirement",by_id[dep],"EXPLICIT_REQUIREMENT_REFERENCE_NOT_RUNTIME_ORDER","DOCUMENTARY_TRACED",[(p,lk(*k),"dependencies")],APPROVAL)
        dgroups=set(split(b["current_decision_refs"]))
        caseset={x[3:] for x in eby[k]}
        assert dgroups==set().union(*(set(split(cases[x]["decision_refs"])) for x in caseset))
        assert set(re.findall(GROUP_ID,r["dependencies"]))<=dgroups
        for group in sorted(dgroups):
            assert decisions[(group,)]["status"]=="OPEN"
            edge("requirement",k,"SUBJECT_TO_DECISION_GROUP","decision_group",(group,""),"OPEN","CONDITIONAL_PENDING",[(REQ+"wp05-backward-reconciliation.csv",lk(*k),"current_decision_refs"),(REQ+"wp05-open-decisions.csv",group,"status")],APPROVAL)
        for gid in sorted(set(re.findall(GOV_ID,r["dependencies"]))):
            gp,gkey,gfield,gstatus=gov[gid]
            status="CONDITIONAL_PENDING" if gid in ("D-006","D-007") else "REFERENCE_ONLY"
            edge("requirement",k,"REFERENCES_GOVERNANCE_DECISION","governance_decision",(gid,""),gstatus,status,[(p,lk(*k),"dependencies"),(gp,gkey,gfield)],APPROVAL)
        disp=""
        historical=(rid,b["prior_review_version"])
        if historical in conditional:
            cr=conditional[historical];disp=cr["final_owner_disposition"]
            assert cr["final_owner_acceptance_ref"]==APPROVAL and a["scope_of_approval"] in ("CONDITIONAL_PHASE2_CHECK_SELECTION_NOT_SELECTED","SHOULD_RETAINED_OWNER_ACCEPTED_PROTOCOL_PENDING")
            edge("requirement",k,"CONDITIONAL_SELECTION","historical_disposition",historical,disp,"CONDITIONAL_PENDING",[(REQ+"wp05-conditional-dispositions-retained.csv",lk(*historical),"final_owner_disposition"),(REQ+"wp05-backward-reconciliation.csv",lk(*k),"prior_review_version/current_version"),(REQ+"wp05-final-owner-acceptance-register.csv",lk(*k),"scope_of_approval")],APPROVAL)
        exts=Counter(ext for _,ext in sby[k])
        methods={cases[x]["verification_method"] for x in caseset}
        assert methods==set(split(r["verification_method"]))
        ver_phases=set().union(*(set(phase_ids(cases[x]["responsible_phase"])) for x in caseset))
        # Display scopes only; permission and semantic qualifiers remain on exact individual edges.
        row={
            "requirement_id":rid,"requirement_version":ver,"requirement_type":r["type"],"title":r["title"],"priority":r["priority"],"requirement_status":r["status"],
            "approved_row_sha256":a["approved_row_sha256"],"documentary_approval_ref":a["owner_acceptance_ref"],"approval_date":a["accepted_date"],"scope_of_approval":a["scope_of_approval"],
            "authoritative_source_ref":r["source"],"source_point_count":len(sby[k]),"full_source_count":exts["Full"],"partial_source_count":exts["Partial"],"pending_source_count":exts["Pending"],
            "criterion_count":len(cby[k]),"case_design_count":len(caseset),"criterion_case_relation_count":len(eby[k]),"planned_verification_methods":display(methods),
            "module_ids":display(byrel["IN_MODULE"]),"scenario_ids":display(byrel["IN_SCENARIO"]),"capability_ids":display(byrel["USES_CAPABILITY"]),"release_gate_ids":display(byrel["REFERENCES_GATE"]),
            "target_phase_ids":display(byrel["TARGET_PHASE"]),"final_verification_phase_id":"PHASE-10","verification_phase_ids":display(ver_phases),
            "dependency_ids":display(deps),"decision_group_ids":display(dgroups),"conditional_disposition":disp,
            "raw_scope_links":r["scope_links"],"raw_dependencies":r["dependencies"],"scope_qualification":" | ".join(notes) if notes else "EXPLICIT_TYPED_SCOPE",
            "execution_status":"NOT_TESTED","lifecycle_trace_status":"PLANNED","baseline_commit":BASE
        }
        for f in ("design_ref","adr_ref","issue_ref","implementation_ref","verification_execution_ref","evidence_ref","product_owner_acceptance_ref"):row[f]="Not yet available"
        summary.append(row)
        scope_ledger.append({"requirement_id":rid,"requirement_version":ver,"source_path":p,"raw_scope_links":r["scope_links"],"typed_scope_edges":len(typed),"qualification":row["scope_qualification"]})
    output=[]
    for k,(state,auth) in sorted(edges.items()):
        prov=sorted(locs[k])
        output.append(dict(zip(REL,(*k,state,*(";".join(v[i] for v in prov) for i in range(3)),auth,BASE))))
    assert len({tuple(r[f] for f in REL[:8]) for r in output})==len(output)
    out.mkdir(exist_ok=True,parents=True)
    (out/"evidence").mkdir(exist_ok=True)
    write(out/"requirements-traceability-matrix.csv",MATRIX,summary)
    write(out/"requirements-traceability-relations.csv",REL,output)
    write(out/"evidence/scope-normalisation-ledger.csv",list(scope_ledger[0]),scope_ledger)
    write(out/"evidence/scope-residual-register.csv",list(residual[0]),residual)
    print("summary",len(summary),"columns",len(MATRIX),"relations",len(output),"types",len({r["relation_type"] for r in output}))
    print("relation counts",dict(sorted(Counter(r["relation_type"] for r in output).items())))
    print("residual counts",dict(sorted(Counter(r["classification"] for r in residual).items())))
    print("scope residual affected requirements",len({r["requirement_id"] for r in residual}))
    print("direct governance decision IDs",len({r["to_id"] for r in output if r["relation_type"]=="REFERENCES_GOVERNANCE_DECISION"}))
    print("conditional exact historical disposition relations",sum(r["relation_type"]=="CONDITIONAL_SELECTION" for r in output))
    print("RTM construction PASS: documentary candidate only")

if __name__=="__main__":
    build(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
