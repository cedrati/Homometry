# Résumé de astar_libres.txt (annexe ; aucune preuve n'en dépend)
import re,sys
blocs=open(sys.argv[1] if len(sys.argv)>1 else 'astar_libres.txt').read().split('== A* ')[1:]
print("p s | classes | % avec libre | |T| moyen avec/sans | rangs libres | min|T| (classes, avec libre)")
for b in blocs:
    h=re.match(r'p=(\d+) support (\d+)',b); p,s=map(int,h.groups())
    d={k.strip():int(v) for k,v in re.findall(r'^(.*?) : (-?\d+)$',b,re.M)}
    na,nb=d.get('avec libre : nb',0),d.get('sans libre : nb',0)
    ma=d['avec libre : somme |T|']/na if na else float('nan'); mb=d['sans libre : somme |T|']/nb
    rs={k.split('=')[1]:v for k,v in d.items() if k.startswith('actif libre, r=')}
    Ts=sorted(int(k[4:6]) for k in d if k.startswith('|T|=') and k.endswith('classes'))
    t0=Ts[0]; c0=d['|T|=%02d : classes'%t0]; l0=d.get('|T|=%02d : avec libre'%t0,0)
    print(f"{p} {s} | {d['classes']} | {100*na/d['classes']:.2f} | {ma:.2f}/{mb:.2f} | {rs} | {t0} ({c0}, {l0})")
