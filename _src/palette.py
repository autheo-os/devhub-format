"""Palette from the topic: the colours a terminal and git already use for file roles (ANSI / git diff).
Each file role in the format gets one hue. Verifies contrast and CIE76 distance at build time."""
import itertools, math
ROLES=["index","vercel","fluid","src","site"]   # root redirect, vercel.json, fluid.json, _src, site
SIGNAL="red"
DARK  ={"bg":"#0d1117","panel":"#161b22","text":"#e6edf3","muted":"#9aa7b4","line":"#2d333b",
        "index":"#79c0ff","vercel":"#e3b341","fluid":"#d2a8ff","src":"#39c5cf","site":"#56d364","red":"#ff7b72"}
LIGHT ={"bg":"#f7f5ef","panel":"#ffffff","text":"#1c2128","muted":"#57606a","line":"#d8d4c8",
        "index":"#0b61b8","vercel":"#8a5a00","fluid":"#7b3fc4","src":"#0a7480","site":"#1a7f37","red":"#b42318"}
def _rgb(h): h=h.lstrip('#'); return [int(h[i:i+2],16) for i in (0,2,4)]
def _lin(c):
    c/=255; return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def lum(h): r,g,b=[_lin(x) for x in _rgb(h)]; return 0.2126*r+0.7152*g+0.0722*b
def contrast(a,b):
    la,lb=sorted((lum(a),lum(b)),reverse=True); return (la+0.05)/(lb+0.05)
def lab(h):
    r,g,b=[_lin(x) for x in _rgb(h)]
    x=(0.4124*r+0.3576*g+0.1805*b)/0.95047; y=0.2126*r+0.7152*g+0.0722*b; z=(0.0193*r+0.1192*g+0.9505*b)/1.08883
    f=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    return (116*f(y)-16,500*(f(x)-f(y)),200*(f(y)-f(z)))
def dE(a,b): return math.dist(lab(a),lab(b))
def verify():
    rep=[]
    for name,P in (("dark",DARK),("light",LIGHT)):
        hues=ROLES+[SIGNAL]
        for h in hues:
            c=contrast(P[h],P["bg"]); cp=contrast(P[h],P["panel"])
            assert c>=4.5 and cp>=4.5,(name,h,round(c,2),round(cp,2))
        d=min((dE(P[a],P[b]),a,b) for a,b in itertools.combinations(hues,2))
        assert d[0]>=30,(name,d)
        rep.append((name,round(min(contrast(P[h],P['bg']) for h in hues),2),round(d[0],1),d[1],d[2]))
        assert contrast(P["text"],P["bg"])>=7 and contrast(P["muted"],P["bg"])>=4.5
    return rep
if __name__=="__main__": print(verify())
