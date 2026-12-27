"""Re-run of compare_cited.py without the four PDFs (one was misread as 452,954 words). Also prints the plain percentages the blog post uses.
Reads page_features.json only; changes nothing. Original output is kept in compare_cited_output.txt."""
import json,os,math,statistics as st,numpy as np
from scipy.stats import norm,false_discovery_control
H=os.path.dirname(os.path.abspath(__file__)); a=json.load(open(os.path.join(H,'..','data','page_features.json'),encoding='utf8'))
d=[f for f in a if '.pdf' not in f['url'].lower()]; C=[f for f in d if f['cited']]; U=[f for f in d if not f['cited']]; T=[f for f in d if f['gpos']]; O=[f for f in C if not f['gpos']]
print(f'pages {len(a)}, PDFs removed {len(a)-len(d)}, left {len(d)}: cited {len(C)} (outside top ten {len(O)}), uncited top ten {len(U)}; top ten {len(T)}, cited {sum(bool(f["cited"]) for f in T)}')
pc=lambda g,k:f'{sum(bool(f[k]) for f in g)}/{len(g)} {100*sum(bool(f[k]) for f in g)/len(g):.0f}%'
print('\nRaw, cited vs uncited'); [print(' ',k,pc(C,k),'|',pc(U,k)) for k in ('toc','faq_section','schema_faq','visible_updated','byline','byline_person')]
print('  words median',st.median(f['words'] for f in C),st.median(f['words'] for f in U),'| outside top ten',st.median(f['words'] for f in O))
m=lambda g:[f['mod_age_months'] for f in g if f.get('mod_age_months') is not None]
print('  modified within 12 months',*(f'{sum(x<=12 for x in m(g))}/{len(m(g))} {100*sum(x<=12 for x in m(g))/len(m(g)):.0f}%' for g in (C,U)))
print('  same, top-ten pages only, cited vs uncited',*(f'{sum(x<=12 for x in m(g))}/{len(m(g))} {100*sum(x<=12 for x in m(g))/len(m(g)):.0f}%' for g in ([f for f in T if f['cited']],U)))
print('\nTop ten only: share cited with / without the feature')
for k in ('toc','visible_updated','faq_section','schema_faq','byline','byline_person','key_takeaways','first120_match','title_match'):
    print(' ',k,pc([f for f in T if f[k]],'cited'),'|',pc([f for f in T if not f[k]],'cited'))
B=["slug_match","title_match","h1_match","first120_match","definition_early","toc","key_takeaways","faq_section","schema_faq","schema_article","schema_breadcrumb","byline","byline_person","visible_date","visible_updated","reading_time","author_bio_box","inline_cta"]
N=["words","h2","question_h2","lists","tables","images","numbers_per1k","external_links","internal_links","mod_age_months"]
def fit(X,y):
    X=np.column_stack([np.ones(len(y))]+X); w=np.zeros(X.shape[1])
    for _ in range(50):
        p=1/(1+np.exp(-X@w)); W=p*(1-p)+1e-9; A=X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]); w+=np.linalg.solve(A,X.T@(y-p))
    return w,np.sqrt(np.diag(np.linalg.inv(A)))
R=[]
for k in B+N:
    r=[f for f in T if f.get(k) is not None]; x=np.array([float(f[k]) for f in r]); sd=x.std(); x=(x-x.mean())/sd if k in N else x
    w,s=fit([x,np.log([f['gpos'] for f in r])],np.array([bool(f['cited']) for f in r],float)); R.append((k,math.exp(w[1]),2*(1-norm.cdf(abs(w[1]/s[1]))),len(r),sd if k in N else None,(math.exp(w[1]-1.96*s[1]),math.exp(w[1]+1.96*s[1]))))
q=false_discovery_control([r[2] for r in R]); print('\nTop ten, holding position constant: odds ratio, p, adjusted p')
for (k,o,p,n,sd,ci),qq in sorted(zip(R,q),key=lambda t:t[0][2]): print(f'  {k:18s} {o:5.2f} (95% range {ci[0]:.2f} to {ci[1]:.2f}) p={p:.4f} adj={qq:.3f} n={n}'+(f' per SD ({sd:.0f})' if sd else '')+('  *' if qq<.05 else ''))
