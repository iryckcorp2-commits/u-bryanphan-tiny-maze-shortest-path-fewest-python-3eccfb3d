import os,glob
f=glob.glob('/input/*.in')[0];i=os.path.basename(f)[:-3]
d=open(f).read().split();p=1;o=[]
for _ in range(int(d[0])):
 r,c=map(int,d[p:p+2]);p+=2;g='#'.join(d[p:p+r]);p+=r;w=c+1
 q=[g.find('S')];v=set(q);a=-1
 for k in range(len(g)+1):
  if g.find('E') in q:a=k;break
  q=list({n for y in q for n in(y+1,y-1,y+w,y-w)if 0<=n<len(g)and n not in v and g[n]!='#'})
  v|=set(q)
  if not q:break
 o+=str(a),
os.makedirs('/output',exist_ok=1);open(f'/output/{i}.out','w').write('\n'.join(o)+'\n')
