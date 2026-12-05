import pickle,pandas as pd,numpy as np
d=pd.DataFrame(pickle.load(open('/tmp/rv/sd.pkl','rb')),columns=['id','stake','nflop','nsd','hero','role','frac','raised','allin','cat'])
N=['högt kort (luft)','par','två par','triss','stege','färg','kåk','fyrtal','färgstege']
d['stake']=d.stake.str.replace('.0','',regex=False)
print(d.stake.value_counts().head())
d=d[~d.allin]  # inga all-in före river
def tab(x):
    v=x.cat.value_counts(normalize=True).reindex(range(9),fill_value=0)*100
    return v
groups={}
for st in ['0.5/1','alla']:
    s=d if st=='alla' else d[d.stake=='0.5/1']
    hu=s[(s.nsd==2)&~s.raised]
    groups[(st,'Alla visade händer på river')]=s
    groups[(st,'Checkat ned river (HU)')]=hu[hu.role=='checkdown']
    groups[(st,'Bettade river, synad (HU)')]=hu[hu.role=='bettor']
    b=hu[hu.role=='bettor']
    groups[(st,'  bet < 50 %')]=b[b.frac<50]
    groups[(st,'  bet 50–100 %')]=b[(b.frac>=50)&(b.frac<=100)]
    groups[(st,'  bet > 100 %')]=b[b.frac>100]
    groups[(st,'Synade river-bet (HU)')]=hu[hu.role=='caller']
for st in ['0.5/1','alla']:
    rows=[]
    for (s2,lab),x in groups.items():
        if s2!=st: continue
        v=tab(x); rows.append([lab,len(x)]+[round(v[i],1) for i in range(8,-1,-1)])
    print('\n',st); print(pd.DataFrame(rows,columns=['grupp','n']+N[::-1]).to_string(index=False))
d.to_pickle('/tmp/rv/sd_df.pkl')
