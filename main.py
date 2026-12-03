import json,os,re
W=lambda s:re.findall(r'\w+',s)
f=os.listdir('/input')[0];n,m,h,g=json.load(open('/input/'+f)).values()
s={w.lower()for w in W(g)if w[2:]};r=[]
for x in h:
 if x[:6]=='user: ':
  w=W(x[6:])
  if s&{v.lower()for v in w if v[2:]}:r+=[v for v in w if v[0].isupper()and v!='I']
y=' '.join([n,"yay hug nap calm vent hype visit game".split()["happy sad tired anxious angry excited lonely bored".split().index(m)]]+list(dict.fromkeys(r)))
c=[x[11:]for x in h if x[:11]=='companion: ']
if c and[w.lower()for w in W(y)]==[w.lower()for w in W(c[-1])]:y+=' hey'
e=[];c=''
for v in dict.fromkeys(w for w in W(g)if w[0].isupper()and w!='I'):
 if c and len(c)+len(v)>99:e.append(c);c=v
 else:c=c+' '+v if c else v
if c:e.append(c)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':y,'remember':e})+'\n')
