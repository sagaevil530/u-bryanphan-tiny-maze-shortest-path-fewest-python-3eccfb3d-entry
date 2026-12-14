import os;i=os.listdir('/input')[0];t=iter(open('/input/'+i).read().split()[1:]);o=''
for r in t:
 w=int(next(t))+1;g='#'*w+'#'.join(next(t)for r in[0]*int(r))+'#'*w;e=g.index('E');d=0;f={g.index('S')};s=f
 while f:f={a for p in f for r in(1,-1,w,-w)if g[a:=p+r]>'#'}-s;d+=e not in s;s|=f
 o+=f'{[-1,d][e in s]}\n'
open('/output/'+i[:-2]+'out','w').write(o)