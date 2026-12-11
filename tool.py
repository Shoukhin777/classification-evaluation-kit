# Created and owned by Shoukhin.
"""Evaluate labeled model predictions without connecting to an AI service."""
import argparse
import json

def ratio(a,b):
    return a/b if b else 0.0

def evaluate(labels,cases):
    if not isinstance(labels,list) or not labels or any(not isinstance(x,str) or not x.strip() for x in labels):
        raise ValueError("nonempty label list required")
    if len(set(labels))!=len(labels):
        raise ValueError("duplicate labels")
    if not isinstance(cases,list) or not cases:
        raise ValueError("nonempty case list required")
    labels=sorted(labels)
    index={name:i for i,name in enumerate(labels)}
    n=len(labels)
    if n>200:
        raise ValueError("at most 200 labels supported")
    matrix=[[0]*(n+1) for _ in labels]
    for case in cases:
        if not isinstance(case,dict) or "expected" not in case or "predicted" not in case:
            raise ValueError("expected and predicted required")
        expected,predicted=case["expected"],case["predicted"]
        if not isinstance(expected,str) or expected not in index or (predicted is not None and (not isinstance(predicted,str) or predicted not in index)):
            raise ValueError("unknown label")
        matrix[index[expected]][n if predicted is None else index[predicted]]+=1
    total=len(cases)
    abstained=sum(row[n] for row in matrix)
    correct=sum(matrix[i][i] for i in range(n))
    classes=[]
    for i,label in enumerate(labels):
        tp=matrix[i][i]
        support=sum(matrix[i])
        predicted_count=sum(row[i] for row in matrix)
        precision=ratio(tp,predicted_count)
        recall=ratio(tp,support)
        f1=ratio(2*tp,support+predicted_count)
        classes.append({"label":label,"support":support,"predicted_count":predicted_count,
                        "precision":precision,"recall":recall,"f1":f1})
    return {"cases":total,"correct":correct,"abstained":abstained,
            "accuracy":ratio(correct,total),"coverage":ratio(total-abstained,total),
            "selective_accuracy":ratio(correct,total-abstained) if total>abstained else None,
            "macro_f1":sum(c["f1"] for c in classes)/n,"classes":classes,
            "matrix_labels":labels,"matrix_columns":labels+[None],"confusion_matrix":matrix}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("object required")
        print(json.dumps(evaluate(x.get("labels"),x.get("cases")),indent=2))
    except (OSError,ValueError):
        p.error("invalid evaluation inventory")
if __name__=="__main__":
    main()
