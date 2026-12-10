#!/usr/bin/env python3
"""Check that a repository follows the DevHub static format.
Usage: python tools/check_format.py [repo-dir]   (exit 1 on any failure)"""
import json, os, re, sys
FRAMEWORK_FILES=["next.config.js","next.config.mjs","next.config.ts","vite.config.js","vite.config.ts","vite.config.mjs",
  "svelte.config.js","nuxt.config.ts","nuxt.config.js","astro.config.mjs","astro.config.ts","gatsby-config.js","angular.json","remix.config.js"]
FRAMEWORK_DEPS=["next","vite","@sveltejs/kit","nuxt","astro","gatsby","@angular/core","@remix-run/react","react-scripts","@vue/cli-service"]
def load(p):
    try: return json.load(open(p,encoding="utf-8-sig")),None
    except FileNotFoundError: return None,"missing"
    except Exception as e: return None,"not valid JSON: %s"%e
def check(root):
    out=[]; ok=lambda n,m: out.append(("ok",n,m)); bad=lambda n,m: out.append(("FAIL",n,m)); warn=lambda n,m: out.append(("warn",n,m))
    v,err=load(os.path.join(root,"vercel.json"))
    site=None
    if err: bad("root vercel.json",err)
    else:
        site=v.get("outputDirectory")
        want={"framework":None,"installCommand":"","buildCommand":"","cleanUrls":True,"fluid":True}
        miss=[k for k,x in want.items() if k not in v or v[k]!=x]
        if miss: bad("root vercel.json","needs %s"%", ".join('"%s": %s'%(k,json.dumps(want[k])) for k in miss))
        elif not site or site in (".","./"): bad("root vercel.json","outputDirectory must name the site folder, not the root")
        else: ok("root vercel.json","framework null, no install or build, outputDirectory \"%s\", cleanUrls, fluid"%site)
        for k in ("routes","builds","version"):
            if k in v: bad("root vercel.json","legacy key \"%s\" present; remove it"%k)
        for r in v.get("rewrites",[]) or []:
            if r.get("source") in ("/(.*)","/:path*","/(.*)/"): bad("root vercel.json","catch-all rewrite %s hides real pages"%r.get("source"))
    if site and not os.path.isdir(os.path.join(root,site)): bad("site folder","\"%s\" does not exist"%site)
    elif site:
        if not os.path.isfile(os.path.join(root,site,"index.html")): bad("site folder","%s/index.html missing"%site)
        else: ok("site folder","%s/index.html present"%site)
        iv,err=load(os.path.join(root,site,"vercel.json"))
        if err=="missing": ok("vercel.json","one file is enough; a second one inside %s/ is optional"%site)
        elif err: bad("inner vercel.json","%s/vercel.json %s"%(site,err))
        elif iv.get("outputDirectory")!=".": bad("inner vercel.json","if you keep %s/vercel.json its outputDirectory must be \".\" (found %r); or delete the file"%(site,iv.get("outputDirectory")))
        else: ok("inner vercel.json","optional file present and correct")
    f,err=load(os.path.join(root,"fluid.json"))
    if err: bad("fluid.json",err)
    else:
        probs=[]
        if not isinstance(f.get("project"),str) or not f.get("project"): probs.append("project must be a non-empty string")
        if site and f.get("static_dir")!=site: probs.append("static_dir %r must equal outputDirectory %r"%(f.get("static_dir"),site))
        if f.get("routes")!=[{"pattern":"/","target":"static"}]: probs.append('routes must be exactly [{"pattern": "/", "target": "static"}]')
        extra=set(f)-{"project","static_dir","routes"}
        if extra: probs.append("unknown fields: %s"%", ".join(sorted(extra)))
        (bad if probs else ok)("fluid.json","; ".join(probs) if probs else "project, static_dir and the one static route")
    idx=os.path.join(root,"index.html")
    if not os.path.isfile(idx): bad("root index.html","missing (redirect to the site folder)")
    else:
        t=open(idx,encoding="utf-8").read()
        m=re.search(r'url=([^"\'>]+)',t)
        tgt=(m.group(1).strip().split("/index.html")[0].strip("/") if m else "")
        if site and tgt!=site: bad("root index.html","redirect should point at %s/ (found %s)"%(site,m.group(1) if m else "none"))
        else: ok("root index.html","redirects to %s/"%site)
        if "favicon.svg" not in open(idx,encoding="utf-8").read(): warn("root index.html","does not link favicon.svg")
    vi=os.path.join(root,".vercelignore")
    if os.path.isfile(vi):
        lines=[l.strip() for l in open(vi,encoding="utf-8") if l.strip() and not l.startswith("#")]
        un=[l for l in lines if not l.startswith(("/","!","*"))]
        (bad if un else ok)(".vercelignore","unanchored entries %s; write /%s so it cannot match a folder inside the site"%(un,un[0]) if un else "entries anchored at the root")
    else: warn(".vercelignore","absent (optional; anchor entries with a leading /)")
    pj,err=load(os.path.join(root,"package.json"))
    if not err:
        deps={**pj.get("dependencies",{}),**pj.get("devDependencies",{})}
        hit=[d for d in FRAMEWORK_DEPS if d in deps]
        (bad if hit else ok)("root package.json","framework dependency %s: move the generator into a subfolder"%hit if hit else "no framework dependency")
    hit=[n for n in FRAMEWORK_FILES if os.path.isfile(os.path.join(root,n))]
    (bad if hit else ok)("framework marker files","%s at the root would make the host build it as a framework"%hit if hit else "none at the root")
    if site and os.path.isdir(os.path.join(root,site)):
        sd=os.path.join(root,site); absl=[]; nofav=[]
        for dp,_,fs in os.walk(sd):
            for n in fs:
                if n.endswith(".html"):
                    p=os.path.join(dp,n); t=open(p,encoding="utf-8",errors="ignore").read()
                    if re.search(r'(?:href|src)="/(?!/)',t): absl.append(os.path.relpath(p,sd))
                    if not re.search(r'rel="icon"[^>]*href="[^"]*favicon\.svg"',t) and not re.search(r'href="[^"]*favicon\.svg"[^>]*rel="icon"',t): nofav.append(os.path.relpath(p,sd))
        (warn if absl else ok)("relative links","root-absolute links in %s: fine at a domain root, break under a sub-path; prefer relative"%absl[:4] if absl else "no root-absolute href or src")
        (warn if nofav else ok)("favicon","no icon link in %s"%nofav[:4] if nofav else "every page links an icon")
        if not os.path.isfile(os.path.join(sd,"favicon.svg")): warn("favicon","%s/favicon.svg missing"%site)
    return out
if __name__=="__main__":
    root=sys.argv[1] if len(sys.argv)>1 else "."
    res=check(root); fails=0
    for s,n,m in res:
        print("%-4s  %-22s %s"%(s,n,m)); fails+= s=="FAIL"
    print("\n%d checks, %d failed"%(len(res),fails)); sys.exit(1 if fails else 0)
