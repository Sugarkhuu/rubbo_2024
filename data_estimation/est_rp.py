import pandas as pd, numpy as np
def rd(f):
    d=pd.read_csv(f+'.csv',index_col=0,parse_dates=True).iloc[:,0].astype(float); return d
cl3=rd('IR3TIB01CLM156N'); us3=rd('IR3TIB01USM156N'); fx=rd('CCUSMA02CLM618N')
cl10=rd('IRLTLT01CLM156N'); us10=rd('IRLTLT01USM156N')
q=lambda s: s.resample('QS').mean()
D=pd.DataFrame({'cl3':q(cl3),'us3':q(us3),'fx':q(fx),'cl10':q(cl10),'us10':q(us10)}).dropna()
D=D['2004-07-01':]
def ar1(x):
    x=pd.Series(x).dropna(); y=x.values[1:]; X=np.c_[np.ones(len(y)),x.values[:-1]]
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
    return b[1], e.std(ddof=2), x.std()
# (1) long-yield spread (annual %) -> quarterly log gross premium
sp=(D.cl10-D.us10)/400
r,s,sd=ar1(sp-sp.mean()); print('10y spread: rho=%.3f innov sd=%.4f uncond sd=%.4f n=%d'%(r,s,sd,len(sp)))
for a,b in [('2004-07-01','2019-07-01'),('2004-07-01','2026-07-01')]:
    x=sp[a:b]; print(a,b,'rho,innov,sd',ar1(x-x.mean()))
# (2) ex-post UIP wedge: quarterly
ds=np.log(D.fx).diff().shift(-1)   # depreciation t->t+1
w=((D.cl3-D.us3)/400 - ds).dropna()
r2,s2,sd2=ar1(w-w.mean()); print('ex-post UIP wedge: rho=%.3f innov sd=%.4f uncond sd=%.4f'%(r2,s2,sd2))
# (3) wedge excluding fx forecast error: smooth with 4q MA of realized depreciation as expectation
for lab,x in [('3m rate diff only',(D.cl3-D.us3)/400)]:
    print(lab,ar1(x-x.mean()))
# (4) quarterly depreciation sd
print('dlog S sd', np.log(D.fx).diff().std())
pd.DataFrame({'spread10y':sp,'wedge':w}).to_csv('rp_series.csv')
