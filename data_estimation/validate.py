import pandas as pd, numpy as np
def rd(f): return pd.read_csv(f+'.csv',index_col=0,parse_dates=True).iloc[:,0].astype(float)
cpi=rd('CHLCPIALLQINMEI'); fx=rd('CCUSMA02CLM618N'); cl3=rd('IR3TIB01CLM156N')
fxq=fx.resample('QS').mean(); iq=cl3.resample('QS').mean()
D=pd.DataFrame({'cpi':cpi,'fx':fxq,'i':iq/400}).dropna()
D['pi']=np.log(D.cpi).diff(); D['ds']=np.log(D.fx).diff()
def nw_ols(y,x,L):
    X=np.c_[np.ones(len(x)),x]; b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
    Xe=X*e[:,None]; S=Xe.T@Xe
    for l in range(1,L+1):
        w=1-l/(L+1); G=Xe[l:].T@Xe[:-l]; S+=w*(G+G.T)
    XX=np.linalg.inv(X.T@X); V=XX@S@XX; return b[1],np.sqrt(V[1,1])
rows=[]
for lab,(a,b) in {'2004Q3-2023Q4':('2004-07-01','2023-10-01'),'2004Q3-2019Q4':('2004-07-01','2019-10-01')}.items():
    d=D[a:b].dropna()
    print(lab,'n=%d sd(pi)=%.4f sd(dS)=%.4f sd(i)=%.4f corr(pi,dS)=%.3f'%(len(d),d.pi.std(),d.ds.std(),d.i.std(),d.pi.corr(d.ds)))
    r={'sample':lab,'sd_pi':d.pi.std(),'sd_dS':d.ds.std(),'sd_i':d.i.std(),'corr':d.pi.corr(d.ds)}
    for h in [0,1,2,4,8]:
        cum=sum(d.pi.shift(-j) for j in range(h+1))
        dd=pd.DataFrame({'y':cum,'x':d.ds}).dropna()
        b_,se=nw_ols(dd.y.values,dd.x.values,h+2)
        print('  PT(h=%d) = %.3f (se %.3f)'%(h,b_,se)); r['pt%d'%h]=b_; r['se%d'%h]=se
    rows.append(r)
pd.DataFrame(rows).to_csv('../results/validation_data_moments.csv',index=False)
