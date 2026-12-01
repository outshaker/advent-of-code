import sys
from collections import Counter
from math import prod

fn = sys.argv[1] if len(sys.argv) > 1 else 'd1.txt'
f = open(fn, encoding='utf8')
lns = list(map(str.strip, f.readlines())) # 去除結尾換行
f.close()

ids = [int(ln) for ln in lns if ln]
top3 = Counter(ids).most_common(3)
print(top3)
print(prod(i for i, _ in top3))

# part 2
cnt = Counter(ids)
low3 = sorted(cnt.items(), key=lambda t: t[1])[:3]
print(low3)
print(prod(i for i, _ in low3))
