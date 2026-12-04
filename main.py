import os,json,re
W=lambda s:re.findall(r"\w+",s)
A=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
f=os.listdir('/input')[0]
n,m,h,g=json.load(open('/input/'+f)).values()
s=n+' '+"yay hype friend heart rest quest safe rant".split()["helstbaa".find(m[0])+(m[2]=='g')]
p=[]
for w in h:
 if w[0]=='c':p=W(w[11:].lower())
 elif set(W(g.lower()))&{w for w in W(w[6:].lower())if w[2:]}:s+=' '+' '.join(A(w[6:]))
if W(s.lower())==p:s+=' a'
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':s,'remember':A(g)}))
