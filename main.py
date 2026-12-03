# Sweetheart: one warm reply per turn, sized to stay tiny.
import json,os,re
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug rest calm vent woohoo together game'.split()))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(o,exist_ok=True)
for f in os.listdir(i):
 if f[-3:]=='.in':
  c=json.loads(open(i+'/'+f,'rb').read());n,m,h,g=c['name'],c['mood'],c['history'],c['message']
  k={w.lower()for w in W(g)if len(w)>2};r=[];s=''
  for x in h:
   if x[0]=='u'and k&{w.lower()for w in W(x[6:])}:r+=N(x[6:])
   if x[0]=='c':s=x[11:]
  r=list(dict.fromkeys(r));p=f"{n}, {M[m]}! I am here"+(", thinking of "+", ".join(r)if r else"")+"."
  if len(p)>400:p=f"{n}, {M[m]}! "+", ".join(r)+"."
  if[w.lower()for w in W(p)]==[w.lower()for w in W(s)]:p=p[:-1]+" truly."
  ns=list(dict.fromkeys(N(g)));e=[', '.join(ns[j:j+2])for j in range(0,len(ns),2)]
  open(o+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e})+'\n')
