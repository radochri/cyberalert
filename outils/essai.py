import subprocess,sys
sys.path.insert(0,'outils')
import maj_fuites as m
r=subprocess.run(["curl","-sSL","-m","60","-A",m.AGENT,"-w","\n%{http_code}",m.FLUX],capture_output=True)
b,code=r.stdout.rsplit(b"\n",1);o=[f"HTTP {code.decode()} {len(b)} octets {r.stderr.decode()[:200]}"]
try:
    A=m.analyser(b);old={l.split('|')[2]:l for l in open('fuites.txt').read().split('\n')[1:] if l}
    o.append(f"{len(A)} articles, du {A[-1]['d']} au {A[0]['d']}, categories {set(a['q'] for a in A)}; connus présents {sum(a['s'] in old for a in A)}")
    for a in A:
        b=m.belge(a);k=old.get(a['s'])
        if b or k: o+=[("= " if k else "NOUVEAU ")+str(a['d'])[:16]+" "+str(b)+" "+a["q"]+" "+m.ligne(a,b), "  connu: "+k if k else "  "+" ... ".join(a['corps'][max(0,x.start()-40):x.end()+40] for x in list(m.re.finditer(m.BELGE,a['corps'],m.re.I))[:2])]
    n,x,y=m.fusionner(open('fuites.txt').read(),A);o.append(f'FUSION +{x} confirmes {y} total {len(n)}')
except Exception as e: o.append(repr(e)+str(b[:200]))
open('essai.txt','w').write('\n'.join(o)+'\n')
