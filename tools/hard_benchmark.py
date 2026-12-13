"""Prepare and score an offline, repeated three-arm benchmark. Never calls a model."""
import argparse
import ast
import json
from pathlib import Path
from statistics import mean,pstdev

ROOT=Path(__file__).resolve().parents[1]
CONDITIONS=("none","generic","skill")
GENERIC="Be careful, verify your answer, and state what you did not test if the response permits."
KEYS=("id","skill","prompt","expected")
SLICE_CASES=[
    (["a","b","c","d"],1,2,["b","c"]),
    (["a","b"],1,9,["b"]),
    (["a","b"],0,0,[]),
    (["a","b"],9,2,[]),
    ([],0,3,[]),
    ([1,2,3,4,5,6],3,2,[4,5]),
]


def fixtures():
    cases=[row for f in (ROOT/"benchmarks/hard"/name for name in ("artifacts.json","code.json","product.json")) for row in json.loads(f.read_text())]
    assert 15<=len(cases)<=20 and len({r["id"] for r in cases})==len(cases)
    assert all(all(k in r for k in KEYS) and isinstance(r["expected"],dict) and r["expected"] for r in cases)
    assert all((ROOT/"skills"/r["skill"]/"SKILL.md").is_file() for r in cases)
    return cases


def slice_proof(value):
    """Evaluate restricted list-slice expressions against undisclosed-to-runner cases."""
    if not isinstance(value,str) or len(value)>160:
        return False
    try:
        tree=ast.parse(value,mode="eval")
        allowed=(ast.Expression,ast.Subscript,ast.Name,ast.Load,ast.Slice,ast.Constant,
                 ast.BinOp,ast.Add,ast.Sub,ast.Tuple,ast.List,ast.UnaryOp,ast.USub)
        if not all(isinstance(n,allowed) for n in ast.walk(tree)):
            return False
        if any(isinstance(n,ast.Name) and n.id not in {"visible","offset","limit"} for n in ast.walk(tree)):
            return False
        if any(isinstance(n,ast.Constant) and (type(n.value)!=int or abs(n.value)>10_000) for n in ast.walk(tree)):
            return False
        code=compile(tree,"<candidate-slice>","eval")
        return all(eval(code,{"__builtins__":{}},{"visible":v,"offset":o,"limit":n})==target
                   for v,o,n,target in SLICE_CASES)
    except (SyntaxError,TypeError,IndexError,ValueError,OverflowError):
        return False


def equivalent(actual, expected):
    return type(actual)==type(expected) and actual==expected


def score(case,answer):
    if not isinstance(answer,dict):
        return 0
    checks=[equivalent(answer.get(k),v) for k,v in case["expected"].items()]
    for check in case.get("checks",[]):
        if check["kind"]!="slice-expression":
            raise ValueError("unrecognized deterministic check")
        checks.append(slice_proof(answer.get(check["field"])))
    return round(100*sum(checks)/len(checks),4)


def prepare(out):
    out.mkdir(parents=True,exist_ok=True)
    for name in CONDITIONS:
        data=[]
        for c in fixtures():
            row={"id":c["id"],"prompt":c["prompt"]}
            if name=="generic":row["guidance"]=GENERIC
            if name=="skill":
                skill=ROOT/"skills"/c["skill"]
                # Pass skill instructions and its field guide, not examples, graders or keys.
                guides=[(skill/"SKILL.md").read_text()]
                field=skill/"references"/"field-guide.md"
                if field.is_file(): guides.append(field.read_text())
                row["guidance"]="\n\n".join(guides)
            data.append(row)
        (out/f"input-{name}.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    print(f"Prepared {len(data)} tasks per arm; no model run.")


def read_arm(out,arm,repeat,ids):
    rows=json.loads((out/f"output-{arm}-{repeat}.json").read_text())
    if not isinstance(rows,list) or len(rows)!=len(ids):
        raise ValueError("missing or duplicate cases in submitted run")
    mapping={r["id"]:r["answer"] for r in rows}
    if set(mapping)!=ids:raise ValueError("submitted IDs do not match fixture IDs")
    return mapping


def results(out,repeats):
    cases=fixtures()
    ids={x["id"] for x in cases}
    measurements={arm:[read_arm(out,arm,t,ids) for t in range(1,repeats+1)] for arm in CONDITIONS}
    per_case=[]
    for c in cases:
        scores={arm:[score(c,r[c["id"]]) for r in measurement] for arm,measurement in measurements.items()}
        per_case.append({"id":c["id"],"skill":c["skill"],
                         "scores":scores,"means":{k:round(mean(v),3) for k,v in scores.items()}})
    scores_by_run={arm:[mean(r["scores"][arm][i] for r in per_case) for i in range(repeats)] for arm in CONDITIONS}
    report={"cases":len(cases),"repeats_per_arm":repeats,"responses":len(cases)*repeats*3,
            "arms":{a:{"run_means":[round(s,3) for s in ss],"overall_mean":round(mean(ss),3),"population_sd":round(pstdev(ss),3)} for a,ss in scores_by_run.items()},
            "did_not_beat_generic":[r["skill"] for r in per_case if r["means"]["skill"]<=r["means"]["generic"]],
            "per_case":per_case}
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["prepare","score"])
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--repeats",type=int,default=3)
    a=p.parse_args()
    if a.action=="prepare":prepare(a.work)
    else:
        if a.repeats<1: p.error("positive repeats required")
        results(a.work,a.repeats)
