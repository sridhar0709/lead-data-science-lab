"""Reproducible decision studies. All inputs are synthetic."""
from pathlib import Path
import json
import numpy as np
from scipy.stats import norm, binomtest
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import roc_auc_score, brier_score_loss

def experiment(seed=710):
    rng=np.random.default_rng(seed)
    assignment=rng.integers(2,size=40000)
    purchase=rng.random(len(assignment)) < .12+.014*assignment
    n=np.bincount(assignment)
    rates=np.bincount(assignment,weights=purchase)/n
    mismatch=binomtest(int(n[1]),len(assignment),.5).pvalue
    lift=rates[1]-rates[0]
    se=np.sqrt(np.sum(rates*(1-rates)/n))
    lo,hi=lift+np.array([-1,1])*norm.ppf(.975)*se
    return dict(users=n.tolist(),conversion=rates.tolist(),split_p=mismatch,
                lift=lift,interval=[lo,hi],net_per_user=25*lift-.15,
                decision='Investigate allocation' if mismatch<.01 else
                ('Roll out' if lo*25>.15 else 'Hold'))

def forecast(seed=711):
    rng=np.random.default_rng(seed)
    t=np.arange(420)
    y=rng.poisson(90+.19*t+25*np.sin(2*np.pi*t/7))
    x=np.column_stack([t,np.sin(2*np.pi*t/7),np.cos(2*np.pi*t/7)])
    folds=[]
    for start in range(280,420,28):
        model=Ridge().fit(x[:start],y[:start])
        actual=y[start:start+28]
        pred=np.maximum(0,model.predict(x[start:start+28]))
        baseline=np.tile(y[start-7:start],4)
        folds.append([float(np.abs(actual-z).mean()) for z in (pred,baseline)])
    model,naive=np.mean(folds,axis=0)
    wins=sum(a<b for a,b in folds)
    return dict(folds=folds,model_mae=model,baseline_mae=naive,wins=wins,
                decision='Pilot' if wins>=4 and model<.9*naive else 'Keep baseline')

def monitor(seed=712):
    rng=np.random.default_rng(seed)
    def cohort(shift):
        x=rng.normal(size=(6000,3))
        x[:,0]+=shift
        score=x[:,0]*(1.4-1.6*shift)+.7*x[:,1]-.8
        return x,rng.binomial(1,1/(1+np.exp(-score)))
    x,y=cohort(0)
    model=LogisticRegression().fit(x,y)
    metrics=[]
    for shift in (0,1):
        z,truth=cohort(shift)
        prob=model.predict_proba(z)[:,1]
        metrics.append(dict(auc=roc_auc_score(truth,prob),brier=brier_score_loss(truth,prob),
                            feature_shift=(z[:,0].mean()-x[:,0].mean())/x[:,0].std()))
    ref,live=metrics
    return dict(reference=ref,current=live,drift_alert=bool(abs(live['feature_shift'])>.5),
                decision='Pause and investigate' if ref['auc']-live['auc']>.05 else 'Continue')

if __name__=='__main__':
    out=Path(__file__).parent/'results.json'
    out.write_text(json.dumps({f.__name__:f() for f in (experiment,forecast,monitor)},indent=2)+'\n')
    import re
    review = out.with_name("review.html")
    html = review.read_text(encoding="utf-8")
    html = re.sub(r"const data=.*?;\nconst el=",lambda _: "const data="+out.read_text().strip()+";\nconst el=",html,flags=re.S)
    review.write_text(html,encoding="utf-8")
