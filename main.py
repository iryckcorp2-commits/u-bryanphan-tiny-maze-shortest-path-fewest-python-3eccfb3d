import os
p='/input/';f=os.listdir(p)[0]
i=iter(open(p+f).read().split());n=next
o=''
for _ in[0]*int(n(i)):
 r,c=int(n(i)),int(n(i));h='#'*-~c;g=h+'#'.join(n(i)for _ in[0]*r)+h;s,e=map(g.find,'SE');q=v={s};a=0
 while q and e not in q:q={p+d for p in q for d in(1,-1,-~c,~c)if g[p+d]!='#'}-v;v|=q;a+=1
 o+=f'{a*bool(q)or-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)