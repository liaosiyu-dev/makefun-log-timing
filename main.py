import os,re
f=os.listdir('/input')[0]
t=sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+f).read())))
open('/output/'+f[:-2]+'out','w').write(f'{t}')
