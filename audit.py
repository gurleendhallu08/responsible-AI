"""Threshold-based fairness diagnostics on artificial scores."""
import csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read_rows():
    with open(ROOT/'data/decisions_demo.csv',newline='',encoding='utf-8') as f:
        return [{**r,'actual':int(r['actual']),'score':float(r['score'])} for r in csv.DictReader(f)]
def safe_div(num,den): return num/den if den else None
def evaluate(rows,threshold=.5):
    if not 0<=threshold<=1: raise ValueError('Threshold must be within 0–1')
    tp=fp=tn=fn=0
    for r in rows:
        pred=r['score']>=threshold;actual=bool(r['actual'])
        if pred and actual: tp+=1
        elif pred: fp+=1
        elif actual: fn+=1
        else: tn+=1
    return {'n':len(rows),'tp':tp,'fp':fp,'tn':tn,'fn':fn,
        'selection_rate':safe_div(tp+fp,len(rows)),'tpr':safe_div(tp,tp+fn),
        'fpr':safe_div(fp,fp+tn),'precision':safe_div(tp,tp+fp),'accuracy':safe_div(tp+tn,len(rows))}
def audit(rows,threshold=.5):
    groups={g:evaluate([r for r in rows if r['group']==g],threshold) for g in sorted({r['group'] for r in rows})}
    measures={}
    for field in ('selection_rate','tpr','fpr'):
        vals=[r[field] for r in groups.values()]
        measures[field+'_gap']=max(vals)-min(vals) if vals and all(v is not None for v in vals) else None
    rates=[r['selection_rate'] for r in groups.values()]
    measures['min_max_selection_ratio']=safe_div(min(rates),max(rates)) if rates and all(v is not None for v in rates) else None
    return {'threshold':threshold,'groups':groups,'overall':evaluate(rows,threshold),'comparisons':measures}
if __name__=='__main__':
    report=audit(read_rows())
    out=ROOT/'outputs/summary.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
