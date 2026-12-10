from bisect import*
import glob
for f in glob.glob('/input/*.in'):
 d=list(map(int,open(f).read().split()));i=1;o=[]
 while i<len(d):
  n=d[i];i+=1;t=[]
  for x in d[i:i+n]:j=bisect_left(t,x);t[j:j+1]=x,
  i+=n;o+=str(len(t)),
 open('/output/'+f[7:-3]+'.out','w').write('\n'.join(o))
