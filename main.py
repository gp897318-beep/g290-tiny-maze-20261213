o=open
from os import*
e=environ.get;i=listdir(d:=e('MAKEFUN_INPUT_DIR','/input'))[0];s=o(d+'/'+i).read().split();p=1;z=''
while p<len(s):
 R,C=map(int,s[p:p+2]);p+=2;w=C+1
 g='#'*w+'#'.join(s[p:p+R])+'#'*w;p+=R
 f={g.index('S')};v={*f};t=g.index('E');n=0
 while f and t not in f:
  n+=1;f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]!='#'and y not in v and not v.add(y)}
 z+=f'{n*(t in f)or-1}\n'
o(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+i[:-2]+'out','w').write(z)
