import bisect,os
f='/input/'+os.listdir('/input')[0]
a=[*map(int,open(f).read().split())]
i=1;o=''
while a[i:]:
 s=[]
 for x in a[i+1:i+1+a[i]]:j=bisect.bisect_left(s,x);s[j:j+1]=x,
 o+=f'{len(s)}\n';i+=1+a[i]
open(f.replace('in','out'),'w').write(o)
