#!/usr/bin/env python3
"""Generate site/ for devhub-format. Run from the repo root: python _src/build.py
Output is committed; the host runs no build. The build fails when the repo breaks its own format."""
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import palette, check_format
import guide

ROOT = os.path.abspath(os.path.join(HERE, ".."))
SITE = os.path.join(ROOT, "site")
BASE = "https://devhub-format.shadw.app"
REPO = "https://github.com/autheo-os/devhub-format"
PAL = palette.verify()

css = open(os.path.join(HERE, "style.css"), encoding="utf8").read()
css = re.sub(r"\{([LD])\[(\w+)\]\}", lambda m: (palette.LIGHT if m.group(1) == "L" else palette.DARK)[m.group(2)], css)
css = css.replace(".band{background:var(--hbg);color:var(--htext);border-bottom:6px solid var(--zone)}",
                  ".band{background:var(--hbg);color:var(--htext);border-bottom:6px solid var(--hzone)}")
for r in palette.ROLES:
    css += "\nbody.z-%s{--zone:var(--%s);--hzone:var(--h%s)}" % (r, r, r)
css += "\nbody.z-home{--zone:var(--index);--hzone:var(--hindex)}body.z-check{--zone:var(--site);--hzone:var(--hsite)}\n"


def E(s):
    return html.escape(s, quote=False)


def code(text):
    return "<pre><code>%s</code></pre>" % E(text.strip("\n"))


def table(head, rows):
    h = "".join("<th>%s</th>" % x for x in head)
    b = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (h, b)


def callout(t, body, no=False):
    return '<div class="callout%s"><b class="t">%s</b>%s</div>' % (" no" if no else "", t, body)


def steps(items):
    return '<ol class="steps">' + "".join("<li>%s</li>" % i for i in items) + "</ol>"


PAGES = [
    ("files.html", "Copy the files", "site", "Copy the files", "Every file of a working project, ready to copy. Four files plus your site.", "Start"),
    ("layout.html", "Layout", "index", "The layout", "What goes in the repository, and why the root stays plain static.", "Layout"),
    ("vercel-json.html", "vercel.json", "vercel", "vercel.json", "One file, six keys. Nothing else is needed.", "Configure"),
    ("fluid-json.html", "fluid.json", "fluid", "fluid.json", "Three fields and one route. The host reads it strictly.", "Configure"),
    ("build.html", "Build", "src", "The build process", "Build on your machine, commit the output, run nothing on the host.", "Build"),
    ("deploy.html", "Deploy", "site", "Deploy on DevHub", "From a repository to a live address, then to your own domain.", "Deploy"),
    ("checklist.html", "Checklist", "check", "Checklist and fixes", "Check a repo in one command, and what each failure means.", "Verify"),
]
NAV = [("index.html", "Home", "index")] + [(f, l, r) for f, l, r, _, _ in guide.GPAGES] + [("developers.html", "The format", "site")]
DEVFILES = {p[0] for p in PAGES} | {"developers.html"}
ICON = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="6" fill="#0d1117"/>'
        '<path d="M6 9h8l2 3h10v11H6z" fill="none" stroke="#56d364" stroke-width="2"/>'
        '<path d="M11 18l3 3 7-7" fill="none" stroke="#e3b341" stroke-width="2.4"/></svg>')


def shell(file, title, desc, zone, body, hero=None, kicker="", lead="", h1=None):
    url = BASE + "/" + ("" if file == "index.html" else file)
    links = []
    for f, l, r in NAV:
        cur = ' aria-current="page"' if (f == file or (f == "developers.html" and file in DEVFILES)) else ""
        c = "index" if r in ("index", "check") else r
        links.append('<a href="%s" style="--c:var(--h%s)"%s>%s</a>' % (f, c, cur, l))
    head = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>%s</title><meta name=\"description\" content=\"%s\">"
        '<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="canonical" href="%s">'
        '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
        '<meta property="og:type" content="website"><meta property="og:url" content="%s">'
        '<meta property="og:image" content="%s/og.png"><meta name="twitter:card" content="summary_large_image">'
        '<link rel="stylesheet" href="styles.css"></head><body class="z-%s">'
        '<a class="skip" href="#main">Skip to content</a>'
        '<header class="top"><div class="bar"><a class="brand" href="index.html">%sdevhub-format</a>'
        '<nav class="main" aria-label="Pages">%s</nav></div></header>'
    ) % (E(title), E(desc), url, E(title), E(desc), url, BASE, zone, ICON, "".join(links))
    top = hero or ('<div class="band"><div class="in"><div class="kicker">%s</div><h1>%s</h1><p class="lead">%s</p></div></div>'
                   % (E(kicker), E(h1 or title), E(lead)))
    foot = ('<footer class="foot"><div class="bar">devhub-format: the static format DevHub, Shadw and Vercel deploy as is · '
            '<a href="%s">source on GitHub</a> · status as of 10 December 2026</div></footer></body></html>') % REPO
    return head + top + '<main id="main">%s</main>' % body + foot


def pager(file):
    i = [p[0] for p in PAGES].index(file)
    prev = ("developers.html", "The format") if i == 0 else (PAGES[i - 1][0], PAGES[i - 1][3])
    nxt = PAGES[i + 1] if i < len(PAGES) - 1 else None
    n = '<a href="%s">%s →</a>' % (nxt[0], nxt[3]) if nxt else ""
    return '<div class="pager"><a href="%s">← %s</a>%s</div>' % (prev[0], prev[1], n)


ROOT_V = """{
  "framework": null,
  "installCommand": "",
  "buildCommand": "",
  "outputDirectory": "site",
  "cleanUrls": true,
  "fluid": true
}"""
INNER_V = ROOT_V.replace('"site"', '"."')
FLUID = """{
  "project": "my-app",
  "static_dir": "site",
  "routes": [{ "pattern": "/", "target": "static" }]
}"""
Q = "&quot;"
BODY = {}

BODY["files.html"] = "<article>" + "".join([
    "<p>This is a complete, working project. Create these files exactly, put your own pages in <code>site/</code>, and it deploys. Names are for a project called <code>my-app</code>; change <code>my-app</code> in <code>fluid.json</code> to yours.</p>",
    "<h2>1. vercel.json</h2>", code(ROOT_V),
    "<h2>2. fluid.json</h2>", code(FLUID),
    "<h2>3. index.html</h2>", code('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>my-app</title><link rel="icon" href="site/favicon.svg" type="image/svg+xml"><meta http-equiv="refresh" content="0; url=site/"></head><body><a href="site/">my-app</a></body></html>'),
    "<h2>4. site/index.html</h2>", "<p>Your real site. At minimum:</p>",
    code('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>my-app</title><link rel="icon" href="favicon.svg" type="image/svg+xml"></head><body><h1>Hello</h1></body></html>'),
    "<p>Put every page, picture and style your site needs in <code>site/</code>, linked with short paths like <code>about.html</code> or <code>styles.css</code>.</p>",
    callout("Rules that prevent every common failure", "<ul><li>The folder named in <code>vercel.json</code> and <code>fluid.json</code> must be the same, and must exist.</li><li>Do not put <code>package.json</code>, <code>next.config.js</code> or <code>vite.config.js</code> in the top folder.</li><li>Use short links (<code>about.html</code>), never ones starting with <code>/</code>.</li></ul>"),
    "<h2>Then check and deploy</h2>",
    steps(["Run the checker: <code>python tools/check_format.py .</code> It says OK or tells you exactly what to fix. Or ask an AI agent with the Autheo MCP to run <code>autheo_devhub_format_check</code>.",
           "Push the folder to GitHub.", "On <a href=\"https://dev.autheo.com\">dev.autheo.com</a> choose New project, paste the GitHub link, press Deploy.",
           "Open <code>my-app.couchflare.app</code>."]),
    pager("files.html"),
]) + "</article>"

BODY["layout.html"] = "<article>" + "".join([
    "<h2>The shape</h2>",
    "<p>A DevHub project is a plain static site. The repository root holds only the static format; the folder that gets served is committed, already built.</p>",
    code("""my-app/
├─ index.html        redirects to site/ for hosts that start at the root
├─ vercel.json       the one config file: six keys, outputDirectory "site"
├─ fluid.json        project, static_dir, one static route
├─ .vercelignore     source folders kept out of the deploy, anchored with /
├─ _src/             generator and content (never deployed)
└─ site/             the built site, served as is
   ├─ index.html
   ├─ favicon.svg
   └─ ...pages, css, images"""),
    '<p>The reference implementation is <a href="https://github.com/autheo-os/autheo-dev-docs">autheo-dev-docs</a>: the same layout with <code>dist/</code> as the served folder, and <code>web/</code>, <code>scripts/</code> and <code>tests/</code> as source.</p>',
    "<h2>Why each file exists</h2>",
    table(["File", "Why", "Without it"], [
        ["<code>vercel.json</code> at the root", "Tells the host to serve one folder and build nothing.", "The host guesses a framework and tries to build."],
        ["<code>fluid.json</code>", "The project file DevHub reads: name, served folder, one static route.", "The project is not recognised as a static site."],
        ["<code>index.html</code> at the root", "Redirects to the site folder for hosts that open the repo root.", "A directory listing or a 404 on those hosts."],
        ["<code>.vercelignore</code>", "Keeps source, tests and data out of the deploy.", "Everything in the repo is uploaded."],
    ]),
    "<h2 id=\"served\">site/: the served folder</h2>", "<p>Everything DevHub serves comes from this one folder, already built: pages, styles, images, the favicon and its own <code>vercel.json</code>. Nothing in it is generated on the host. The <a href=\"deploy.html\">deploy page</a> shows how it gets live.</p>", "<h2>Keep the root free of framework markers</h2>",
    "<p>Hosts look at marker files before they honour <code>\"framework\": null</code>. A root <code>package.json</code> with a framework dependency, or a <code>next.config.*</code> or <code>vite.config.*</code>, gets the repository built as that framework, and no static deployment comes out.</p>",
    callout("Rule", "<p>Put any generator that has dependencies (Next.js, Vite, a build script) in a subfolder such as <code>web/</code> or <code>_src/</code>. Its build writes the served folder, and you commit that output. A root <code>package.json</code> with only plain dev tools, as autheo-dev-docs has, is fine.</p>"),
    "<h2>Anchor <code>.vercelignore</code> at the root</h2>",
    "<p>Write <code>/_src/</code>, not <code>_src/</code>. An unanchored entry also matches a folder of the same name inside the served site and silently drops it. autheo-dev-docs ignores <code>/web/</code>, <code>/scripts/</code>, <code>/tests/</code>, <code>/data/</code>, <code>/site/</code> (its Markdown source), <code>/docs/</code> and <code>/README.md</code>.</p>",
    code("/_src/\n/tools/\n/tests/\n/README.md"),
    "<h2>Links and the favicon</h2>",
    '<ul><li>Prefer relative links so the site works at a domain root, under a preview address, and from any Root Directory. A Next.js static export, like autheo-dev-docs, writes root-absolute links; they work at a domain root, and the checker only warns.</li>'
    '<li>Ship <code>favicon.svg</code> in the site folder and link it from every page: <code>&lt;link rel="icon" href="favicon.svg" type="image/svg+xml"&gt;</code>. Link it from the root redirect page too.</li>'
    '<li>Every page is a real <code>.html</code> file. Do not add a catch-all rewrite: it hides real pages.</li></ul>',
    pager("layout.html"),
]) + "</article>"

BODY["vercel-json.html"] = "<article>" + "".join([
    "<h2>The root file</h2>", code(ROOT_V),
    table(["Key", "Value", "What it does"], [
        ["<code>framework</code>", "<code>null</code>", "Turns off framework detection. The host serves files; it does not build an app."],
        ["<code>installCommand</code>", "<code>%s%s</code>" % (Q, Q), "No install step on the host."],
        ["<code>buildCommand</code>", "<code>%s%s</code>" % (Q, Q), "No build step on the host. The site is already built."],
        ["<code>outputDirectory</code>", "the site folder", "The one folder that is served. It must exist and hold <code>index.html</code>."],
        ["<code>cleanUrls</code>", "<code>true</code>", "<code>/about</code> serves <code>about.html</code>, and <code>/about.html</code> redirects to <code>/about</code>."],
        ["<code>fluid</code>", "<code>true</code>", "On Vercel, opts the project into Fluid compute for any function you add later. It has no visible effect on static pages."],
    ]),
    "<h2>You only need this one file</h2>",
    "<p>DevHub reads the root <code>vercel.json</code> and <code>fluid.json</code>. You do not need a <code>vercel.json</code> inside the site folder.</p>",
    callout("Only if you also host on Vercel", "<p>If you set Vercel's <b>Root Directory</b> to the site folder, Vercel can only see that folder. Then, and only then, add a second <code>vercel.json</code> inside it with the same six keys and <code>\"outputDirectory\": \".\"</code>. If you keep one, the checker makes sure it says <code>\".\"</code>.</p>"),
    "<h2>Optional additions</h2>",
    "<p>Add these only when needed. Each is a plain key next to the six.</p>",
    code("""{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "headers": [
    { "source": "/(.*)", "headers": [
      { "key": "X-Content-Type-Options", "value": "nosniff" } ] }
  ],
  "redirects": [
    { "source": "/old", "destination": "/new", "permanent": true }
  ]
}"""),
    "<ul><li><code>$schema</code> gives editors completion and checking.</li><li><code>headers</code> sets security headers, or <code>X-Robots-Tag: noindex</code> while a site is not yet approved for search.</li><li><code>redirects</code> keeps old addresses working after a restructure.</li></ul>",
    callout("Do not add", "<p>Legacy <code>builds</code>, <code>routes</code> and <code>version</code> keys, and a catch-all <code>rewrites</code> entry such as <code>/(.*)</code>. They bring a build back or hide real pages. The checker fails on them in the root <code>vercel.json</code>.</p>", True),
    pager("vercel-json.html"),
]) + "</article>"

ROUTE_OK = "[{ %spattern%s: %s/%s, %starget%s: %sstatic%s }]" % (Q, Q, Q, Q, Q, Q, Q, Q)
BODY["fluid-json.html"] = "<article>" + "".join([
    "<h2>The file</h2>", code(FLUID),
    table(["Field", "Value", "Rule"], [
        ["<code>project</code>", "a name", "The project name. Use the repository name in lower case."],
        ["<code>static_dir</code>", "the site folder", "Must equal <code>outputDirectory</code> in the root <code>vercel.json</code>, and the folder must exist."],
        ["<code>routes</code>", "one entry", "Exactly <code>%s</code>. Nothing else is accepted." % ROUTE_OK],
    ]),
    "<h2>It is read strictly</h2>",
    "<p>The host checks every field. The only route shape it accepts has <code>pattern</code> and <code>target</code>. A Vercel-style route with <code>src</code> and <code>dest</code> fails with <code>missing field `pattern`</code> (the message seen on Shadw).</p>",
    '<div class="tiles"><div class="tile" style="--c:var(--site)"><b>Accepted</b><p><code>{ "pattern": "/", "target": "static" }</code></p></div>'
    '<div class="tile" style="--c:var(--red)"><b>Rejected</b><p><code>{ "src": "/(.*)", "dest": "/index.html" }</code></p></div></div>',
    "<h2>Real examples</h2>",
    table(["Project", "<code>static_dir</code>", "How the folder is made"], [
        ["autheo-dev-docs", "<code>dist</code>", "Markdown rendered by a Next.js static export in <code>web/</code>, checked, then committed"],
        ["autheo-mcp-site", "<code>site</code>", "Generated pages committed as <code>site/</code>"],
        ["A typical generated site", "<code>site</code>", "A script in <code>_src/</code> writes <code>site/</code>"],
    ]),
    "<p>The three differ in the folder name and in what their <code>.vercelignore</code> lists; the format files are otherwise identical, which is the point: a reviewer or a tool can check any project the same way.</p>",
    callout("Check it", "<p>Run <code>python tools/check_format.py</code> from the repository root. It compares <code>static_dir</code> with <code>outputDirectory</code>, validates the route, and rejects unknown fields.</p>"),
    pager("fluid-json.html"),
]) + "</article>"

BODY["build.html"] = "<article>" + "".join([
    "<h2>The principle</h2>",
    "<p>The host runs nothing. It does not install, compile or render. It serves the folder you committed. So the build happens on your machine (or in a script you run), and the result goes into git next to the source.</p>",
    table(["Where", "What lives there", "Deployed?"], [
        ["<code>_src/</code> (or <code>web/</code>, <code>scripts/</code>)", "Generator, content, templates, data", "No: kept out by <code>.vercelignore</code>"],
        ["<code>site/</code> (or <code>dist/</code>)", "The built pages, styles, images, favicon", "Yes: served as is"],
    ]),
    "<h2>Steps</h2>",
    steps([
        "<b>Edit the source.</b> Markdown, data files or templates under <code>_src/</code> or the content folder.",
        "<b>Run the generator.</b> For example <code>python _src/build.py</code> or <code>npm run docs:build</code>. It rewrites the whole served folder.",
        "<b>Let the build check itself.</b> It should fail when the format files are missing or disagree, when a link is broken, or when a page is missing from the sitemap.",
        "<b>Preview.</b> <code>python -m http.server 4200 --directory site</code>, then open <code>http://localhost:4200</code>.",
        "<b>Commit the source and the output together.</b> A stale <code>site/</code> deploys stale pages.",
        "<b>Push.</b> DevHub builds nothing; it serves what you pushed.",
    ]),
    "<h2>What a good build checks</h2>",
    "<p>autheo-dev-docs runs <code>scripts/check-dist.mjs</code> after every build. The same ideas apply to any generator:</p>",
    "<ul><li>One top-level heading per page, and page text equal to the source.</li><li>Every local link and fragment resolves.</li><li>The search index and sitemap list exactly the pages that exist.</li><li>The deploy files (<code>vercel.json</code> twice, <code>fluid.json</code>, the redirect) are present and agree.</li><li>A provenance file records which source produced which output, so a stale folder is caught.</li></ul>",
    "<p>This repository checks the first four itself: <code>_src/build.py</code> runs the same checker you can run by hand, and fails the build on any failure.</p>",
    "<h2>If your generator is Next.js</h2>",
    "<p>Keep it in a subfolder (<code>web/</code>) and export static output:</p>",
    code("""// web/next.config.mjs
export default {
  output: "export",
  images: { unoptimized: true },
};"""),
    "<ul><li>Read search parameters in the browser, not in server code: a static export has no server.</li><li>Move route handlers to functions in a root <code>api/</code> folder if you need any.</li><li>Move <code>redirects()</code> and <code>headers()</code> into <code>vercel.json</code>.</li><li>Do not redirect the project's own preview address to a domain that is not attached yet.</li><li>Copy the export into the served folder (<code>dist/</code>) and commit it.</li></ul>",
    callout("Windows note", "<p>If a build fails only on a checkout with Windows line endings, set <code>git config core.autocrlf false</code> and check out again. Generators that compare file contents are the usual cause.</p>"),
    "<h2>Dependencies</h2>",
    "<p>Prefer none. This site's generator is one Python file with no packages. If you need packages, keep them in the generator's own folder, never as framework dependencies of the repository root.</p>",
    pager("build.html"),
]) + "</article>"

BODY["deploy.html"] = "<article>" + "".join([
    '<p><span class="tag">Status as of 10 December 2026</span> DevHub is live at <a href="https://dev.autheo.com">dev.autheo.com</a>, also reachable at <a href="https://couchflare.com">couchflare.com</a>. The steps follow the Autheo developer docs; the deploy API is as documented there.</p>',
    "<h2>Deploy</h2>",
    steps([
        "<b>Check the repo.</b> Run <code>python tools/check_format.py</code> from a clone of this repository, pointing it at your project, and it passes: and the repository builds from a clean checkout.",
        "<b>Create a project</b> on DevHub and connect the GitHub repository. DevHub also detects frameworks such as Next.js, Vite and SvelteKit, or runs a Dockerfile; a static-format repo needs none of that.",
        "<b>Deploy.</b> Every branch or pull request gets a preview, and each deployment can be rolled back.",
        "<b>Read the logs</b> and open the address.",
        "<b>Set secrets and a domain</b> when you are ready for production.",
    ]),
    "<h2>Three ways in</h2>",
    table(["Way", "How", "Use it for"], [
        ["Dashboard", 'Connect a repository at <a href="https://dev.autheo.com">dev.autheo.com</a>', "The first deploy, settings, domains, usage"],
        ["API", "<code>POST /v1/git/deploy</code> on <code>https://dev.autheo.com/cloud</code>, with an API key", "Scripts and CI"],
        ["MCP server", "An agent calls <code>check_project_name</code> and <code>deploy_git</code> through the Autheo MCP", "Letting an AI agent deploy for you; writes are opt-in"],
    ]),
    "<h2>Where it appears</h2>",
    "<p>Until you add your own domain, a project is served on a subdomain of <code>couchflare.app</code>, named after the project: <code>my-app.couchflare.app</code> (as DevHub's owners describe it). Per the DevHub docs, every branch or pull request also gets a preview.</p>",
    "<h2>Add your own domain</h2>",
    "<p>From the project's Domains page, enter the domain and pick the project. DevHub checks the domain's current DNS and then lists exactly what to change at your registrar, for wherever the domain lives today.</p>",
    '<figure class="shot"><img src="custom-domain-dialog.png" width="790" height="470" alt="The Set up a custom domain dialog on DevHub: a domain field, a project selector, Back and Next buttons"><figcaption>The custom-domain dialog on DevHub, 7 December 2026.</figcaption></figure>',
    steps([
        "Open <b>Domains</b> and choose to add a domain.",
        "Type the domain, for example <code>app.example.com</code>, and select the project.",
        "Press <b>Next</b>. Read the DNS check, then make the listed change at your registrar.",
        "Wait for DNS to update, then open the domain. The <code>couchflare.app</code> address should keep working; confirm on your project.",
    ]),
    "<h2>The same repo on Shadw and Vercel</h2>",
    "<p>Because the format is plain static, the same repository also deploys on Shadw at <code>https://&lt;repo-name&gt;.shadw.app</code> and on Vercel; this repository is built that way and is checked against the same rules. Repositories get moved or mirrored between organisations, and the site deploys unchanged from any of them.</p>",
    callout("Not covered here", "<p>Smart contracts run on the chain, and a DevHub app is an off-chain workload. Databases are created separately on DevHub. This page covers the static-site format only.</p>"),
    pager("deploy.html"),
]) + "</article>"

BODY["checklist.html"] = "<article>" + "".join([
    "<h2>Check a repo in one command</h2>",
    code("python tools/check_format.py ../my-app   # a repo beside this clone\npython tools/check_format.py .            # the current folder"),
    "<p>The checker needs only Python 3. It prints one line per rule and exits with a failure if any rule fails. A <code>warn</code> line is advice, not a failure.</p>",
    table(["Rule", "Fails when"], [
        ["root <code>vercel.json</code>", "a key is missing or wrong, the folder is the root itself, or a legacy key or catch-all rewrite is present"],
        ["site folder", "the folder or its <code>index.html</code> is missing"],
        ["optional <code>site/vercel.json</code>", "present but <code>outputDirectory</code> is not <code>.</code> (delete it, you do not need it)"],
        ["<code>fluid.json</code>", "missing, <code>static_dir</code> differs, the route is not the one static route, or there are unknown fields"],
        ["root <code>index.html</code>", "missing, or the redirect does not point at the site folder"],
        [".vercelignore", "an entry is not anchored with <code>/</code>"],
        ["root <code>package.json</code> and markers", "a framework dependency, <code>next.config.*</code> or <code>vite.config.*</code> sits at the root"],
    ]),
    "<h2>Before you deploy</h2>",
    "<ul><li>The checker passes.</li><li>The site folder was rebuilt, and source and output are in the same commit.</li><li>Every page links <code>favicon.svg</code>.</li><li>Links are relative.</li><li>Open the site through a local server and click every nav link.</li><li>A deep page reloads directly (no SPA fallback needed).</li></ul>",
    "<h2>When something goes wrong</h2>",
    table(["Symptom", "Cause", "Fix"], [
        ["The host tries to build a framework", "A framework dependency or config file at the root", "Move the generator into a subfolder; commit the built output"],
        ["Every page 404s but the home page works", "Pages are in the wrong folder, or a rewrite hides them", "Put pages in the served folder; remove any catch-all rewrite"],
        ["Blank page, styles missing", "Root-absolute asset paths under a sub-path", "Use relative paths such as <code>styles.css</code>"],
        ["<code>missing field `pattern`</code>", "<code>fluid.json</code> uses Vercel-style <code>src</code> and <code>dest</code> routes", "Use <code>%s</code>" % ROUTE_OK],
        ["Old content after a push", "The site folder was not rebuilt or not committed", "Run the generator and commit the output with the source"],
        ["Fails on Vercel only, with Root Directory set to the site folder", "Vercel cannot see the root <code>vercel.json</code>", "Add <code>site/vercel.json</code> with the same six keys and <code>outputDirectory: %s.%s</code>" % (Q, Q)],
        ["A folder inside the site vanishes", "An unanchored <code>.vercelignore</code> entry matched it", "Write <code>/_src/</code>, not <code>_src/</code>"],
        ["Custom domain does not resolve", "DNS not changed yet, or still propagating", "Follow the DNS check; the <code>couchflare.app</code> address works meanwhile"],
    ]),
    "<h2>Start from the template</h2>",
    '<p>The <a href="%s/tree/main/template">template folder</a> is a complete, working starter that already passes the checker. Copy it, rename the project in <code>fluid.json</code>, replace <code>site/index.html</code>, and push.</p>' % REPO,
    code("# from a clone of this repository\ncp -r template my-app\npython tools/check_format.py my-app\npython -m http.server 4200 --directory my-app/site"),
    pager("checklist.html"),
]) + "</article>"


def row(role, name, claim, href):
    return ('<a class="row" href="%s" style="--c:var(--h%s)"><span class="dot"></span><span class="nm">%s</span>'
            '<span class="cl">%s</span><span class="go">read →</span></a>') % (href, role, name, claim)


HERO = ('<section class="hero" aria-labelledby="h"><div class="in"><div class="kicker" style="color:var(--hsite)">The DevHub deploy format</div>'
        '<h1 id="h">A plain static site, built before it ships.</h1>'
        '<p class="sub">Five parts, the same in every project. DevHub is the Autheo deploy platform; Shadw and Vercel serve the same files. Pick a part to see how it works.</p>'
        '<div class="tree" role="group" aria-label="The repository layout"><div class="hd">my-app/</div>'
        + row("index", "index.html", "Redirects to site/ for hosts that start at the root", "layout.html")
        + row("vercel", "vercel.json", "The one config file: no framework, no build, serve site/", "vercel-json.html")
        + row("fluid", "fluid.json", "project, static_dir and one static route", "fluid-json.html")
        + row("src", "_src/", "Generators stay here; the output is committed", "build.html")
        + row("site", "site/", "What DevHub serves, as is", "layout.html#served")
        + "</div></div></section>")
HOME = '<div class="cols"><article>' + "".join([
    "<h2>Deploy properly in five steps</h2>",
    steps(["<b>Copy the files.</b> <a href=\"files.html\">Four files plus your site</a>, or the <a href=\"https://github.com/autheo-os/devhub-format/tree/main/template\">template</a>, or the MCP tool <code>autheo_devhub_format_template</code>.",
           "<b>Put your pages in <code>site/</code>.</b> Short links only.",
           "<b>Check.</b> <code>python tools/check_format.py .</code> or <code>autheo_devhub_format_check</code>. Fix every <code>FAIL</code>.",
           "<b>Push to GitHub.</b>",
           "<b>Deploy.</b> Paste the link at <a href=\"https://dev.autheo.com\">dev.autheo.com</a> and press Deploy. Your site is at <code>name.couchflare.app</code>."]),
    "<h2>What this is</h2>",
    "<p>DevHub deploys a repository as a static site with no build on the host. Across our static sites the same small format has held: one root <code>vercel.json</code>, a <code>fluid.json</code>, a redirect, and a committed output folder. This site documents that format, ships a checker and a starter, and shows how it deploys.</p>",
    '<div class="tiles">'
    '<div class="tile" style="--c:var(--vercel)"><b>Configure</b><p>One <code>vercel.json</code> and one <code>fluid.json</code>. <a href="vercel-json.html">See the keys</a>.</p></div>'
    '<div class="tile" style="--c:var(--src)"><b>Build</b><p>Generate on your machine, check, commit. <a href="build.html">See the steps</a>.</p></div>'
    '<div class="tile" style="--c:var(--site)"><b>Deploy</b><p>Dashboard, API or MCP, then your own domain. <a href="deploy.html">See how</a>.</p></div></div>',
    "<h2>Start in four commands</h2>",
    code('git clone https://github.com/autheo-os/devhub-format.git\ncp -r devhub-format/template my-app\npython devhub-format/tools/check_format.py my-app\ncd my-app && git init && git add -A && git commit -m "First commit"'),
    '<p>Then connect the repository on <a href="https://dev.autheo.com">DevHub</a>. The <a href="checklist.html">checklist</a> covers what to verify first and what each failure means.</p>',
    '<h2 id="agents">For AI agents: the MCP template</h2>',
    "<p>The Autheo MCP server includes two read-only tools so an agent can start and verify a compatible project without guessing:</p>",
    table(["Tool", "What it does"], [
        ["<code>autheo_devhub_format_template</code>", "Takes a project name (and optionally the site folder) and returns every file of a compatible project as <code>{path: text}</code>. The agent writes them."],
        ["<code>autheo_devhub_format_check</code>", "Takes <code>{path: text}</code> for a repository and reports each rule as ok, warn or fail, with the fix."],
    ]),
    "<p>Typical agent flow: template, write the files, replace the site, check, push, then deploy with <code>autheo_devhub_deploy_git</code> (an opt-in write tool) or from DevHub. The app appears at <code>https://&lt;project&gt;.couchflare.app</code>.</p>",
    "<h2>Why static</h2>",
    "<ul><li><b>Nothing to break on the host.</b> No install or build means no toolchain on the host to drift, and no package install to fail.</li><li><b>One repo, three hosts.</b> The same files deploy on DevHub, Shadw and Vercel.</li><li><b>Easy to check.</b> Every project has the same shape, so one script can verify them all.</li></ul>",
    '<p>The model repository is <a href="https://github.com/autheo-os/autheo-dev-docs">autheo-dev-docs</a>.</p>',
]) + "</article></div>"


def write(name, s):
    with open(os.path.join(SITE, name), "w", encoding="utf8", newline="\n") as f:
        f.write(s)


os.makedirs(SITE, exist_ok=True)
for f in os.listdir(SITE):
    if f.endswith((".html", ".css", ".xml", ".txt")):
        os.remove(os.path.join(SITE, f))
write("styles.css", css)
write("developers.html", shell("developers.html", "For developers · devhub-format",
      "How a repository is laid out, configured, built and deployed as a static site on DevHub, Shadw and Vercel.", "home", HOME, hero=HERO))
write("index.html", shell("index.html", "Put your website online with DevHub: a guide for everyone",
      "A plain-language guide to putting a website on the internet with Autheo DevHub: sign in, paste your link, press Deploy.", "home", guide.HOME, hero=guide.HOME_HERO))
for f, l, r_, t, lead in guide.GPAGES:
    write(f, shell(f, "%s · DevHub guide" % t, lead, r_, guide.BODY[f], kicker=l, lead=lead, h1=t))
for f, l, r, t, lead, kick in PAGES:
    write(f, shell(f, "%s · devhub-format" % t, lead, r, BODY[f], kicker=kick, lead=lead, h1=t))
write("404.html", shell("404.html", "Page not found · devhub-format", "Page not found", "home",
      '<article><h2>Page not found</h2><p>That page does not exist. <a href="index.html">Back to the start</a>.</p></article>'))
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join("<url><loc>%s/%s</loc></url>\n" % (BASE, u) for u in ["", "developers.html"] + [g[0] for g in guide.GPAGES] + [p[0] for p in PAGES]) + "</urlset>\n")
write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)

fails = [m for s, n, m in check_format.check(ROOT) if s == "FAIL"]
pages = [f for f in os.listdir(SITE) if f.endswith(".html")]
for p in pages:
    t = open(os.path.join(SITE, p), encoding="utf8").read()
    t = re.sub(r"<pre>.*?</pre>", "", t, flags=re.S)
    if t.count("<h1") != 1 and p != "404.html":
        fails.append("%s: needs exactly one h1" % p)
    for h in re.findall(r'href="([^"#:]+?)(?:#[^"]*)?"', t):
        if not os.path.exists(os.path.join(SITE, h)):
            fails.append("%s: broken link %s" % (p, h))
    for h in re.findall(r'src="([^"]+)"', t):
        if not h.startswith("http") and not os.path.exists(os.path.join(SITE, h)):
            fails.append("%s: missing asset %s" % (p, h))
if not os.path.exists(os.path.join(SITE, "og.png")):
    fails.append("site/og.png missing (run _src/og.py)")
if fails:
    print("BUILD FAILED")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("built", len(pages), "pages; palette", PAL)
