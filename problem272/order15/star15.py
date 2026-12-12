"""Direct private-pair check and AP matching for centred rows of sizes 3..15.
Outputs x, AP count, pairs matched, non-AP count, resulting upper bound.
"""
from itertools import combinations
def is_ap(S):
    return len(S)<3 or len({b-a for a,b in zip(S,S[1:])})==1
def check():
    masks=range(1,1<<15)
    rows={s:tuple(i for i in range(15) if (s>>i)&1) for s in masks if s.bit_count()>=3}
    aps={s for s,row in rows.items() if is_ap(row)}
    for x in range(15):
        records={}
        for s in sorted(aps,key=lambda v:(v.bit_count(),v)):
            if (s>>x)&1:
                records[s]=tuple((a,b) for a,b in combinations(rows[s],2) if a!=x and b!=x)
        owners={}
        def place(s,taken):
            for p in records[s]:
                if p in taken: continue
                taken.add(p)
                if p not in owners or place(owners[p],taken):
                    owners[p]=s
                    return True
            return False
        for s in records:
            place(s,set())
        if len(owners)!=len(set(owners.values())) or any(p not in records[s] for p,s in owners.items()):
            raise ValueError("invalid matching")
        extra=len(records)-len(owners)
        if extra>min(x,14-x)//2: raise ValueError((x,extra))
        tested=0
        for s,row in rows.items():
            if not (s>>x)&1 or s in aps: continue
            tested+=1
            for a,b in combinations(row,2):
                if a==x or b==x: continue
                triple=1<<a|1<<b|1<<x
                if all(t&triple!=triple or t&s!=t for t in records): break
            else:
                raise ValueError(("missing private pair",x,row))
        print(x+1,len(records),len(owners),tested,91+extra,flush=True)
if __name__=="__main__":check()
