import re,glob
b=glob.glob('/input/*')[0];g=open('/output/'+b[7:-2]+'out','w')
for o in re.split('\d.*',open(b).read())[2:]:
 d=o.index('\n',1);o='#'*d+o+'#'*d;f=[o.index('S')];s=[0]*len(o)
 for w in f:
  for a in w-1,w+1,w-d,w+d:
   if not s[a]and o[a]>'#':s[a]=s[w]+1;f+=a,
 print(s[o.index('E')]or-1,file=g)
