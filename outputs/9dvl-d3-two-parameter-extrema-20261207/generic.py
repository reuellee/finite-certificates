"""Exact smooth-fiber witness implying generic smoothness; exceptional bases remain."""
import hashlib, json, time
from pathlib import Path
import sympy as s
root=Path.cwd(); out=root/'outputs/9dvl-d3-two-parameter-extrema-20261207'
source=root/'outputs/9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json'
remainder=root/'outputs/9dvl-d3-moving-point-conic-20261203/FINAL_REMAINING.bin'
data=json.loads(source.read_text()); pin=hashlib.sha256(remainder.read_bytes()).hexdigest()
assert pin==data['input_sha256']=='4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e'
u=s.symbols('d f g h i',real=True); d,f,g,h,i=u
y=s.symbols('Y0 Y1 Y2',real=True)
D=sum(s.sympify(r['coefficient'].replace('^','**'),locals=dict(zip(map(str,u),u)))*s.prod(y[k]**n for k,n in enumerate(r['direction_exponents'])) for r in data['homogeneous_cubic_coefficients'])
eq=[s.diff(D,v).subs({d:2,f:3,g:5,h:7,i:4}) for v in y]
results=[]
for patch in range(3):
 t=time.perf_counter(); rest=[y[j] for j in range(3) if j!=patch]
 G=s.groebner([q.subs(y[patch],1) for q in eq],*rest,domain=s.QQ,order='grevlex')
 unit=len(G.polys)==1 and G.polys[0].as_expr()==1
 results.append({'patch':patch,'unit_ideal_at_h7_i4':unit,'basis':[str(p.as_expr()) for p in G.polys]})
 print(results[-1],round(time.perf_counter()-t,2),flush=True)
 assert unit
receipt={'input_sha256':pin,'cubic_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'row':data['row'],'triple':data['triple'],'fixed_base':{'d':2,'f':3,'g':5},'free_base':['h','i'],'patches':results,'whole_source_closures':0}
(out/'GENERIC_REPLAY.json').write_text(json.dumps(receipt,indent=2)+'\n')
