"""Run with Python 3.10+ without any network access or external packages."""
from paths import out, p
import csv
ref={(r['tile'],int(r['i'])):r for r in csv.DictReader((p/'paired.csv').open())}
def gap(d):
    a,b=d['axes']
    return abs(a-b)
def match(d):
    return ref[d['tile'],d['i']]['paired']=='True'
def count(items):
    return sum(float(ref[d['tile'],d['i']]['mixture'])>2 for d in items if match(d))
pool=[d for d in out if gap(d)>1]
rank=lambda items:sorted(items,key=gap,reverse=True)
paired=[d for d in pool if match(d)]
assert (len(pool),len(paired),count(paired))==(403,141,32)
for seq in [pool,rank(pool)]:
    print('First 60: matched, large discrepancies',sum(map(match,seq[:60])), count(seq[:60]))
scores=[]
for tile in sorted(set(d['tile'] for d in paired)):
    sites=[d for d in paired if d['tile']==tile]
    n=len(sites)//2
    if n:
        scores.append((n,count(sites[:n]),count(rank(sites)[:n])))
        print(tile,*scores[-1])
total=list(map(sum,zip(*scores)))
print('Budget, original, ranked',total)
assert len(scores)==25 and total==[59,11,18]
