import pandas as pd, numpy as np
d=pd.read_excel('ggdc10.xlsx','dataset'); c=d[d.Country=='CHL'].set_index(['Variable','Year'])
secs=[s for s in d.columns[5:15]]
va=c.loc['VA'][secs]; emp=c.loc['EMP'][secs]   # VA in constant local currency prices
va=va.astype(float).dropna(axis=1,how='all'); emp=emp.astype(float)
secs=list(va.columns)
lp=np.log(va/emp[secs])
agg=lambda cols: np.log(va[cols].sum(1)/emp[cols].sum(1))
groups={'Resource':['Agriculture ','Mining'],'Manufacturing':['Manufacturing','Utilities','Construction'],
        'Services':[s for s in secs if s not in ['Agriculture ','Mining','Manufacturing','Utilities','Construction']]}
res=[]
for per,(a,b) in {'1990-2011':(1990,2011),'1999-2011':(1999,2011)}.items():
    g=lp.diff().loc[a:b]
    sd10=g.std(); 
    G=pd.DataFrame({k:agg(v).diff().loc[a:b] for k,v in groups.items()})
    tot=agg(secs).diff().loc[a:b]
    print(per,'10-sector annual sd of LP growth:'); print(sd10.round(4).to_string())
    print('  mean over 10 sectors: %.4f  | 3 macro-sectors:'%sd10.mean(), G.std().round(4).to_dict(), '| aggregate %.4f'%tot.std())
    # detrended (HP-like via deviation from sector mean growth is already in std); also robust MAD-based
    mad=(g-g.median()).abs().median()*1.4826
    print('  robust (MAD) mean over sectors %.4f'%mad.mean())
    for rho in [0.9]:
        k=np.sqrt(2*(1+rho**2))
        print('  implied quarterly TFP shock sd (rho=%.1f): 10-sector mean %.4f; 3-macro mean %.4f; aggregate %.4f'%(rho,sd10.mean()/k,G.std().mean()/k,tot.std()/k))
    res.append((per,sd10.mean(),G.std().mean(),tot.std(),mad.mean()))
pd.DataFrame(res,columns=['period','sd10','sd3','sd_agg','mad10']).to_csv('../results/sectoral_vol_chile.csv',index=False)
