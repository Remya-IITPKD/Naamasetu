"""Sentence-encoder check on FLORES-200 devtest (1,012 professionally translated sentences per language). Usage: encoder_flores.py <flores_dir> <minilm|mpnet|labse> <out.json>"""
import sys,json,csv,numpy as np,torch,os
torch.set_num_threads(8)
from sentence_transformers import SentenceTransformer
D,M,O=sys.argv[1:4]
ID=dict(minilm="paraphrase-multilingual-MiniLM-L12-v2",mpnet="paraphrase-multilingual-mpnet-base-v2",labse="LaBSE")
LG={"as":"asm_Beng","gu":"guj_Gujr","kn":"kan_Knda","ml":"mal_Mlym","mr":"mar_Deva","or":"ory_Orya","pa":"pan_Guru","ta":"tam_Taml","te":"tel_Telu"}
m=SentenceTransformer("sentence-transformers/"+ID[M],device="cpu"); rd=lambda c:open(f"{D}/devtest/{c}.devtest",encoding="utf-8").read().split("\n")[:1012]
url=[r["URL"] for r in csv.DictReader(open(f"{D}/metadata_devtest.tsv",encoding="utf-8"),delimiter="\t")]; assert len(url)==1012
enc=lambda x:m.encode(x,batch_size=64,normalize_embeddings=True,show_progress_bar=False)
E=enc(rd("eng_Latn")); same=np.array([[a==b for b in url] for a in url]); np.fill_diagonal(same,False); out={}
for L,c in LG.items():
    T=rd(c); assert all(t.strip() for t in T) and len(T)==1012
    S=E@enc(T).T; d=S.diagonal(); neg=S[same]; off=S[~np.eye(1012,dtype=bool)]
    out[L]=dict(p1_en2x=float((S.argmax(1)==np.arange(1012)).mean()),p1_x2en=float((S.argmax(0)==np.arange(1012)).mean()),mean_true=float(d.mean()),true_ge70=float((d>=.7).mean()),same_article_ge70=float((neg>=.7).mean()),n_same=int(same.sum()),random_ge70=float((off>=.7).mean()))
    print(M,L,out[L],flush=True)
json.dump(out,open(O,"w"),indent=1)
