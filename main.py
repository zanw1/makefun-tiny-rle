import os
import re
a, = os.listdir('/input')
open('/output/'+a[:-2]+'out', 'w').writelines(str(c and len(c) + 1) + b*int(a or 1) for a, b, c in re.findall(r". |(\d*)(\D)(\2*)", open('/input/'+a).read()))