# Table and paired bootstrap for the counts_<lang>.json files
import json,glob,os,numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__))); C={os.path.basename(f)[7:9]:json.load(open(f)) for f in glob.glob(os.path.join(D,"counts_*.json"))}; LS=sorted(C); assert len(LS)==9
S=[s for s in C["as"] if s!="paper"]; M={s:np.concatenate([np.array([C[L][s][p] for p in C[L]["paper"]]) for L in LS]) for s in S}
n=len(M[S[0]]); W=np.random.default_rng(13).multinomial(n,np.ones(n)/n,2000); f=lambda T,i:2*T[...,i]/np.maximum(T[...,i+1]+T[...,i+2],1)
assert abs(f(M["Sem+Pho+Rom|bonus|override"].sum(0),3)-.721)<.001
base=S[0]; o=["# Component ablation of Algorithm 1: signals, entity bonus, phonetic override (pre-annotated reference, before manual verification)","",f"{n} pairs, nine languages. *Sem* without bonus and override is SimAlign-style matching (mutual argmax plus Itermax) on layer-8 mBERT similarity. Differences are against that row, paired bootstrap, 2,000 resamples. The setting used in the paper is the last row.","","| Signals | Bonus | Override | Name P | Name R | Name F1 | All-word F1 | Projected span F1 | Difference | 95% CI |","|---|---|---|---|---|---|---|---|---|---|"]
R={}
for s in S:
    T=M[s].sum(0); d=np.sort(f(W@M[s],6)-f(W@M[base],6)); r=dict(P=T[3]/T[4],R=T[3]/T[5],F=f(T,3),A=f(T,0),sp=f(T,6),d=f(T,6)-f(M[base].sum(0),6),lo=d[50],hi=d[1949]); R[s]={k:float(v) for k,v in r.items()}
    o.append("| "+" | ".join(s.replace("|bonus","|yes").replace("|override","|yes").split("|"))+f" | {r['P']:.3f} | {r['R']:.3f} | {r['F']:.3f} | {r['A']:.3f} | {r['sp']:.3f} | "+("– | – |" if s==base else f"{r['d']:+.3f} | [{r['lo']:+.3f}, {r['hi']:+.3f}] |"))
o+=["","## Effect of the bonus and of the override, other parts fixed","","| Signals | Change | Projected span F1 difference | 95% CI |","|---|---|---|---|"]; E={}
for g in ("Sem","Sem+Pho","Sem+Rom","Sem+Pho+Rom"):
    for nm,a,b in(("add bonus (no override)",f"{g}|bonus|-",f"{g}|-|-"),("add override (no bonus)",f"{g}|-|override",f"{g}|-|-")):
        d=np.sort(f(W@M[a],6)-f(W@M[b],6)); x=f(M[a].sum(0),6)-f(M[b].sum(0),6); E[g+" "+nm]=[float(x),float(d[50]),float(d[1949])]; o.append(f"| {g} | {nm} | {x:+.3f} | [{d[50]:+.3f}, {d[1949]:+.3f}] |")
open(os.path.join(D,"ablation_tables.md"),"w",encoding="utf-8").write("\n".join(o)+"\n"); json.dump(dict(rows=R,effects=E),open(os.path.join(D,"ablation.json"),"w"),indent=1); print("\n".join(o))
