import re,glob;f,=glob.glob('/input/*');h=open('/output'+f[6:-3]+'.out','w')
for c in re.split(r'\d.*\n',open(f).read())[2:]:
 c+='\n';w=c.find('\n')+1;s=c+'#'*w;d=[0]*len(s);q=[s.find('S')]
 for u in q:
  for v in u-1,u+1,u-w,u+w:
   if s[v]>'#'and d[v]<1:d[v]=d[u]+1;q+=v,
 print(d[s.find('E')]or-1,file=h)
