"""Refine the archived swap windows using the same vertices in multiple cliques."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

from jump import IMAGES, Q, PAIRS, TRIPLES
from swaps import reduce_rows


def pair_index(rows):
    images = defaultdict(set)
    for _, _, ds, traces, *_ in rows:
        for p, image in IMAGES:
            d = tuple(int(ds[p.index(i)]) for i in Q)
            ms = [image[int(m, 16)] for m in traces]
            # First two anchors retained, last two new.
            key = d[:2], tuple(sorted(m for m in ms if m & 3 == 3))
            codes = tuple(tuple(2+sum(m & (a | b) == (a | b) for m in ms)
                                for a in (1, 2)) for b in (4, 8))
            images[key].add((d[2:], codes, 13 in ms and 14 in ms))
    return images


def factory(rows):
    images = pair_index(rows)

    def refine(d, ms, adj, bound, table):
        for i, m in enumerate(ms):
            if m.bit_count() != 3:
                continue
            retained = [k for k in Q if m >> k & 1]
            core = [7]
            for j, y in enumerate(ms):
                if i == j:
                    continue
                a = sum(1 << r for r,k in enumerate(retained) if y >> k & 1)
                if a.bit_count() >= 2:
                    core.append(a + 8*(j in adj[i]))
            key = tuple(d[k] for k in retained), tuple(sorted(core))
            best = -1
            for dx, singles in table.get(key, ()):
                dz = 8-dx-len(adj[i])-sum(singles)
                deg = [singles[r]+sum(ms[j] >> k & 1 for j in adj[i])
                       for r,k in enumerate(retained)]
                if dz + max(deg) > 8:
                    continue
                # Unlisted neighbors of i see at most one retained anchor.
                if any(not singles[r] and not singles[s] and
                       all((ms[j] >> retained[r] & 1) == (ms[j] >> retained[s] & 1)
                           for j in adj[i]) for r,s in combinations(range(3),2)):
                    continue
                best = max(best, dz)
            if best < 0:
                return False
            bound[i] = min(bound[i], best)

        blocking = set()
        for i,j in combinations(range(len(ms)),2):
            if j not in adj[i]:
                continue
            pair = ms[i] & ms[j]
            ab = [k for k in Q if pair >> k & 1]
            outside = [3+4*(ms[i] >> k & 1)+8*(ms[j] >> k & 1)
                       for k in Q if k not in ab]
            outside.extend(3+4*(w in adj[i])+8*(w in adj[j])
                           for w,m in enumerate(ms) if w not in (i,j) and m & pair == pair)
            key = tuple(d[k] for k in ab), tuple(sorted(outside))
            best = [-1, -1]
            for ds, codes, both in images.get(key, ()):
                caps = []
                for r,x in enumerate((i,j)):
                    t = ms[x].bit_count()
                    need = [c-(t-1) for c in codes[r]]
                    known = [sum(ms[y] >> k & 1 for y in adj[x]) for k in ab]
                    # All further support contacts meet the trace in just one bit.
                    if any(a < b for a,b in zip(need,known)):
                        break
                    extra = sum(need)-sum(known)
                    caps.append(min(8-max(need),11-ds[r]-t-len(adj[x])-extra))
                if len(caps)==2 and min(caps)>=0:
                    best = list(map(max,best,caps))
                    # Each face opposite an old anchor needs an extension.
                    # The index additionally records these two flags.
                    if both:
                        blocking.add(pair)
            if min(best)<0:
                return False
            bound[i] = min(bound[i],best[0])
            bound[j] = min(bound[j],best[1])
        for pair in PAIRS:
            if pair in blocking:
                continue
            ab = [k for k in Q if pair >> k & 1]
            if all(TRIPLES[k] in ms for k in ab):
                continue
            possible = []
            for i,m in enumerate(ms):
                if m & pair != pair:
                    continue
                if m == pair:
                    if not any(ms[j] & pair == pair for j in adj[i]):
                        possible.append(i)
                elif all(any(ms[j] & (m ^ (1<<k)) == (m ^ (1<<k)) for j in adj[i])
                         for k in ab):
                    possible.append(None)
            if not possible:
                return False
            if len(possible)==1 and possible[0] is not None:
                bound[possible[0]] = min(bound[possible[0]],7)
        return True
    return refine


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for arg in sys.argv[1:]:
        n = int(arg)
        assert n in (53,54)
        source = Path(__file__).with_name(f'iterated{n}.txt').read_text().splitlines()
        rows = []
        for line in source[1:]:
            w,z,ds,traces,mult,lo,hi = line.split()
            rows.append((int(w),int(z),ds,traces,int(mult),int(lo),int(hi)))
        print(n, len(rows), 'starting orbits')
        final = reduce_rows(rows, factory)
        output = source[0]+'\n'+''.join(' '.join(map(str,r))+'\n' for r in final)
        path = Path(__file__).with_name(f'compatible{n}.txt')
        if path.exists():
            assert path.read_text() == output
        else:
            path.write_text(output)
