"""Summarize RC2 digital snapshots. No analog inference."""
import csv,sys,statistics
from collections import Counter
lines=[f'{b}{i+1}' for b,n in [('A',8),('B',9)] for i in range(n)]
def report(path):
    with open(path,newline='') as f:
        reader=csv.reader(f)
        if next(reader)!=['us','sync_ok',*lines]:raise ValueError('Unexpected CSV header')
        rows=[list(map(int,r)) for r in reader]
    if len(rows)!=1536 or any(len(r)!=19 or set(r[1:])-{0,1} for r in rows):raise ValueError('Incomplete or invalid trace')
    gaps=[b[0]-a[0] for a,b in zip(rows,rows[1:])]
    if min(gaps)<=0:raise ValueError('Non-monotonic timestamps')
    print(path,'median/max interval (us)',statistics.median(gaps),max(gaps))
    failures=sum(1-r[1] for r in rows)
    if failures:raise ValueError(f'{failures} invalid signatures. Check reader before learning.')
    for j,name in enumerate(lines,2):
        edges=[b[0] for a,b in zip(rows,rows[1:]) if a[j]<b[j]]
        periods=[b-a for a,b in zip(edges,edges[1:])]
        print(name,'high samples',sum(r[j] for r in rows),'rises',len(edges),'median sampled period (us)',statistics.median(periods) if periods else '-')
    for active in (0,1):
        pairs=Counter()
        for r in rows:
            a,b=r[2:10],r[10:]
            if a.count(active)==b.count(active)==1:
                pairs[f'A{a.index(active)+1}/B{b.index(active)+1}']+=1
        print('Active level',active,'single-pair sample counts',dict(pairs))
    print('Sampling can miss edges. Compare idle with one held key. No voltage or edge slew information.')
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit('Usage: python3 analyze_scan.py FILE.csv ...')
    for path in sys.argv[1:]:report(path)
