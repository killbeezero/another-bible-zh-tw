"""make_bps.py SOURCE TARGET OUT.bps : delta encoder. Data that already exists in the source is only referenced, never stored."""
import sys,zlib
from collections import defaultdict
s,t=(open(f,'rb').read() for f in sys.argv[1:3]);K=6;CAP=400
def num(n):
    o=bytearray()
    while 1:
        x=n&127;n>>=7
        if n==0: o.append(x|128);return bytes(o)
        o.append(x);n-=1
def rel(d): return num(abs(d)<<1|(d<0))
def mlen(a,i,b,j,lim):
    n=0
    while n+256<=lim and a[i+n:i+n+256]==b[j+n:j+n+256]: n+=256
    while n<lim and a[i+n]==b[j+n]: n+=1
    return n
S=defaultdict(list);T=defaultdict(list)
for i in range(len(s)-K+1):
    L=S[s[i:i+K]]
    if len(L)<CAP: L.append(i)
out=bytearray(b'BPS1'+num(len(s))+num(len(t))+num(0))
lit=bytearray();p=so=to=0;alllit=0;idx=0
def flush():
    global lit,alllit
    if lit: out.extend(num((len(lit)-1)<<2|1)+lit);alllit+=len(lit);lit=bytearray()
N=len(t)
while p<N:
    best=(0,0,0)
    if p<len(s):
        n=mlen(s,p,t,p,min(len(s)-p,N-p))
        if n>=4: best=(n+2,0,n)
    k=t[p:p+K];pos=0
    if len(k)==K:
        for j in S.get(k,()):
            n=mlen(s,j,t,p,min(len(s)-j,N-p))
            if n>best[0]: best=(n,2,n);pos=j
        for j in ([p-1] if p else [])+T.get(k,[])[-CAP:]:
            n=mlen(t,j,t,p,N-p)
            if n>=K and n>best[0]: best=(n,3,n);pos=j
    if best[0]:
        n=best[2];flush();out+=num((n-1)<<2|best[1])
        if best[1]==2: out+=rel(pos-so);so=pos+n
        if best[1]==3: out+=rel(pos-to);to=pos+n
        p+=n
    else: lit.append(t[p]);p+=1
    while idx<=p-K:
        if len(set(t[idx:idx+K]))>1: T[t[idx:idx+K]].append(idx)
        idx+=1
flush()
out+=zlib.crc32(s).to_bytes(4,'little')+zlib.crc32(t).to_bytes(4,'little');out+=zlib.crc32(out).to_bytes(4,'little')
open(sys.argv[3],'wb').write(out);print(sys.argv[3],len(out),'literal bytes',alllit)
