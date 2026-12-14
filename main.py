import os,re
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i)
open(o+'/'+f[:-2]+'out','w').write(re.sub(r'. |(\d+)(.)|(.)\3+',lambda m:m[2]*int(m[1])if m[1]else m[3]and f'{len(m[0])}{m[3]}',open(i+'/'+f).read()))
