import pandas as pd, numpy as np
def rd(f): return pd.read_csv(f+'.csv',index_col=0,parse_dates=True).iloc[:,0].apply(pd.to_numeric,errors='coerce')
def hp(x,lam=1600):
    n=len(x); I=np.eye(n); D=np.diff(I,2,axis=0); return np.linalg.solve(I+lam*D.T@D,x)
def ar1(x):
    y=x[1:]; X=np.c_[np.ones(len(y)),x[:-1]]; b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; return b[1],e.std(ddof=2)
out=[]
for name,f in [('copper (pX)','PCOPPUSDM'),('US import prices (pF)','IR'),('oil','DCOILWTICO')]:
    s=rd(f).dropna()['2004-07-01':'2023-10-01'].resample('QS').mean().dropna()
    x=np.log(s.values); 
    for det,xx in [('HP',x-hp(x)),('demean',x-x.mean())]:
        r,sd=ar1(xx); out.append((name,det,r,sd,xx.std())); print('%-24s %-7s rho=%.3f innov sd=%.4f uncond sd=%.4f'%(name,det,r,sd,xx.std()))
pd.DataFrame(out,columns=['series','detrend','rho','innov_sd','uncond_sd']).to_csv('../results/shock_estimates_chile.csv',index=False)
