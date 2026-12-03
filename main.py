import os,json,re
W=re.compile(r'\w+').findall
A=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
S=lambda s:{w.lower()for w in W(s)if w[2:]}
f=os.listdir('/input')[0];n,m,h,g=json.load(open('/input/'+f)).values()
s=S(g);r=[];p=''
for w in h:
 if w[0]=='u'and s&S(w[6:]):r+=A(w[6:])
 if w[0]=='c':p=w[11:]
s=' '.join([n,"yay heart rest safe rant hype friend game".split()["hstaaelb".index(m[0])+(m[2]=='g')]]+sorted(set(r)))
if p and W(s.lower())==W(p.lower()):s+=' ok'
r=[];p=''
for w in sorted(set(A(g))):
 if p and len(p)+len(w)>99:r.append(p);p=w
 else:p=p+' '+w if p else w
if p:r.append(p)
open('/output/'+f[:-2]+'out','w').write(json.dumps({'remember':r,'reply':s})+'\n')
