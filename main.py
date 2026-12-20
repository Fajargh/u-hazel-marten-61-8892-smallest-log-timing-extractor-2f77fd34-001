import re,glob,os
f=glob.glob('/input/*')[0]
s=sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))
os.makedirs('/output',exist_ok=True)
open('/output/'+f[7:-2]+'out','w').write(str(s))
