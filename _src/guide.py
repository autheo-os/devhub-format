"""Plain-language guide pages for devhub-format (imported by build.py). No jargon without a definition."""


def btn(href, label, primary=True):
    return '<a class="btn%s" href="%s">%s</a>' % ("" if primary else " alt", href, label)


def fig(src, w, h, alt, cap):
    return ('<figure class="shot"><img src="%s" width="%d" height="%d" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>') % (src, w, h, alt, cap)


def big(n, title, body, img=""):
    return '<section class="big"><div class="num">%d</div><div class="bd"><h2>%s</h2>%s%s</div></section>' % (n, title, body, img)


GPAGES = [
    ("start.html", "Get started", "site", "Your first site, step by step", "From nothing to a live web address in about ten minutes."),
    ("address.html", "Your address", "vercel", "Your site's address", "The free address you get, and how to use your own domain."),
    ("update.html", "Change and undo", "src", "Change your site, or go back", "How updates go live, and how to return to an earlier version."),
    ("help.html", "Help", "fluid", "If something goes wrong", "The usual problems, in plain words, with the fix."),
    ("words.html", "Words", "index", "Words you will see", "What each technical word means, in one sentence."),
]

HOME_HERO = (
    '<section class="hero simple" aria-labelledby="h"><div class="in">'
    '<div class="kicker" style="color:var(--hsite)">Autheo DevHub guide</div>'
    '<h1 id="h">Put your website on the internet. No expert needed.</h1>'
    '<p class="sub">DevHub turns your website files into a live web address in about a minute. Here is how, in three steps.</p>'
    '<p class="cta">' + btn("start.html", "Start now") + btn("developers.html", "The DevHub format", False) + '</p>'
    '</div></section>')

HOME = "<article>" + "".join([
    big(1, "Sign in",
        '<p>Go to <a href="https://dev.autheo.com">dev.autheo.com</a> and sign in with GitHub, Google, your email, or a crypto wallet. You get a free team space to keep your sites in.</p>'),
    big(2, "Paste your link and press Deploy",
        '<p>Open <b>New project</b>. Paste the link to your website\'s files (a GitHub link) into the box and press <b>Deploy</b>. No GitHub? Upload a <code>.zip</code> of your site instead.</p>',
        fig("devhub-new-project.jpg", 1000, 1046, "The DevHub New project screen: a box for a repository link, a green Deploy button, and links to upload a zip",
            "The New project screen. One box, one button.")),
    big(3, "Open your site",
        '<p>When the build says <b>ready</b>, your site appears on the <b>Projects</b> page with its own address, like <code>your-name.couchflare.app</code>. Click it. It is live.</p>',
        fig("devhub-projects.png", 1920, 1009, "The DevHub Projects page listing each project with its address, usage and recent previews",
            "The Projects page: every site you have, each with its address.")),
    '<h2>Where to go next</h2>',
    '<div class="tiles">'
    '<div class="tile" style="--c:var(--site)"><b>Full walk-through</b><p>Every click, with what you should see. <a href="start.html">Your first site</a>.</p></div>'
    '<div class="tile" style="--c:var(--vercel)"><b>Your own name</b><p>Use <code>www.yourname.com</code> instead. <a href="address.html">Your address</a>.</p></div>'
    '<div class="tile" style="--c:var(--src)"><b>Made a mistake?</b><p>Put an earlier version back. <a href="update.html">Change and undo</a>.</p></div>'
    '<div class="tile" style="--c:var(--fluid)"><b>Stuck?</b><p>Common problems and fixes. <a href="help.html">Help</a>.</p></div></div>',
    '<h2>The DevHub format</h2>',
    '<p>Every DevHub site follows one small format: two <code>vercel.json</code> files, a <code>fluid.json</code>, and a folder of ready pages. Use it by hand, with the checker, or let an AI agent set it up.</p>',
    '<div class="tiles">'
    '<div class="tile" style="--c:var(--vercel)"><b>The format</b><p>Four files, nothing else. <a href="files.html">Copy them</a> or <a href="developers.html">read the format</a>.</p></div>'
    '<div class="tile" style="--c:var(--site)"><b>Starter template</b><p>Copy it and deploy. <a href="https://github.com/autheo-os/devhub-format/tree/main/template">Get the template</a>.</p></div>'
    '<div class="tile" style="--c:var(--src)"><b>Checker</b><p>Check any repo in one command. <a href="checklist.html">Checklist</a>.</p></div>'
    '<div class="tile" style="--c:var(--fluid)"><b>For AI agents</b><p>The Autheo MCP server has <code>autheo_devhub_format_template</code> and <code>autheo_devhub_format_check</code>. <a href="developers.html#agents">Details</a>.</p></div></div>',
]) + "</article>"

BODY = {}

BODY["start.html"] = "<article>" + "".join([
    "<h2>Before you begin</h2>",
    "<p>You need one thing: <b>your website's files</b>. A website is a folder with at least one file called <code>index.html</code>. DevHub needs that folder in one of two places:</p>",
    '<ul><li><b>On GitHub</b> (best). GitHub is a free site that stores folders of files. The link to your folder looks like <code>https://github.com/you/my-site</code>.</li>'
    "<li><b>As a .zip file</b>. Put the folder in a zip and upload it. No GitHub account needed.</li></ul>",
    '<p>New to these words? See <a href="words.html">Words you will see</a>.</p>',
    "<h2>The steps</h2>",
    '<ol class="steps">'
    '<li><b>Open DevHub.</b> Go to <a href="https://dev.autheo.com">dev.autheo.com</a>. If that page is down, <a href="https://couchflare.com">couchflare.com</a> is the same DevHub.</li>'
    "<li><b>Sign in.</b> Choose GitHub, Google, email or a wallet. First time? Choose <b>Sign up</b>.</li>"
    "<li><b>Start a new project.</b> Choose <b>New project</b>. You see one big box.</li>"
    "<li><b>Paste your link.</b> Paste your GitHub link, or choose <b>Upload your own (.zip)</b> and pick your file.</li>"
    "<li><b>Press Deploy.</b> DevHub copies your files, gets them ready and puts them online. This takes about a minute.</li>"
    "<li><b>Open your site.</b> When it says <b>ready</b>, click the address. It looks like <code>my-site.couchflare.app</code>.</li></ol>",
    fig("devhub-new-project.jpg", 1000, 1046, "The DevHub New project screen with the repository box and the Deploy button",
        "Steps 3 to 5 happen on this screen."),
    "<h2>What happens when you press Deploy</h2>",
    "<ol class=\"steps\"><li>DevHub <b>copies</b> your files from GitHub (or your zip).</li>"
    "<li>It <b>prepares</b> them. For a simple site this is nothing more than checking them.</li>"
    "<li>It <b>publishes</b> them and gives the site its address.</li></ol>",
    "<h2>Check that it worked</h2>",
    '<ul><li>The project is listed on the <b>Projects</b> page and says <b>ready</b>.</li><li>Your address opens your site in a new browser tab.</li></ul>',
    fig("devhub-projects.png", 1920, 1009, "The DevHub Projects page listing projects with their addresses",
        "Your site shows up here with its address."),
    '<div class="callout"><b class="t">Name already taken?</b><p>Project names are unique within your team. Pick a different name and deploy again.</p></div>',
    '<div class="callout"><b class="t">Cost</b><p>There is a free Hobby plan. Paid plans are priced in THEO. See the pricing page on <a href="https://dev.autheo.com">dev.autheo.com</a> for current details.</p></div>',
    '<div class="pager"><a href="index.html">← Home</a><a href="address.html">Your address →</a></div>',
]) + "</article>"

BODY["address.html"] = "<article>" + "".join([
    "<h2>The address you get for free</h2>",
    "<p>Every site gets its own address the moment it is online. It is your project's name, then <code>.couchflare.app</code>:</p>",
    "<pre><code>https://my-site.couchflare.app</code></pre>",
    "<p>Share it with anyone. It works as long as the project exists.</p>",
    "<h2>Use your own domain</h2>",
    "<p>A <b>domain</b> is a name you own, like <code>www.mybakery.com</code>. You buy it from a company called a <b>registrar</b>. To show your site on it:</p>",
    '<ol class="steps">'
    "<li>On DevHub, open <b>Domains</b> in the top menu and choose to add a domain.</li>"
    "<li>Type your domain, for example <code>www.mybakery.com</code>, and choose which project it should show.</li>"
    "<li>Press <b>Next</b>. DevHub looks up your domain and tells you exactly what to change, in plain steps, for the company that holds it.</li>"
    "<li>Make that change at your registrar. Internet address changes can take a little while to spread.</li>"
    "<li>Open your domain. Your site should appear. The free <code>.couchflare.app</code> address keeps working too.</li></ol>",
    fig("custom-domain-dialog.png", 790, 470, "The Set up a custom domain dialog: a domain box, a project picker, Back and Next buttons",
        "Type the domain, pick the project, press Next."),
    '<div class="callout"><b class="t">Tip</b><p>Start with a name that has a prefix, like <code>app.mybakery.com</code> or <code>www.mybakery.com</code>. If your plain <code>mybakery.com</code> already does something else, such as email, this keeps it safe.</p></div>',
    '<div class="callout no"><b class="t">Careful</b><p>When you change settings at your registrar, do not delete lines you do not understand. Lines for email and for proving you own the domain must stay.</p></div>',
    "<h2>Which DevHub address do I use?</h2>",
    '<p>The main DevHub is <a href="https://dev.autheo.com">dev.autheo.com</a>. Its backup address is <a href="https://couchflare.com">couchflare.com</a>. Your sites live at <code>.couchflare.app</code>.</p>',
    '<div class="pager"><a href="start.html">← Your first site</a><a href="update.html">Change and undo →</a></div>',
]) + "</article>"

BODY["update.html"] = "<article>" + "".join([
    "<h2>Change your site</h2>",
    "<p>If your files are on GitHub, you change the site by changing the files there. DevHub notices the change and publishes it again.</p>",
    '<ol class="steps">'
    "<li>Edit your files on GitHub (or on your computer, then send them to GitHub).</li>"
    "<li>Save the change to your <b>main</b> branch. That is the version everyone sees.</li>"
    "<li>DevHub builds it again. When it says <b>ready</b>, refresh your address.</li></ol>",
    "<p>Changes saved on any other branch get a separate <b>preview</b> address. You can look at a preview first, and nobody else sees it until you are ready.</p>",
    "<p>Uploaded a zip instead? Make a new zip and deploy again to the same project.</p>",
    "<h2>Go back to an earlier version</h2>",
    "<p>DevHub keeps every earlier version of your site. If a change goes wrong, you can make an earlier version the live one again. This is called a <b>rollback</b>. It is quick, because nothing needs to be rebuilt.</p>",
    '<ol class="steps"><li>Open your project on DevHub and find its list of earlier versions (deployments).</li>'
    "<li>Choose the last version that worked and make it live (the word DevHub uses is <b>promote</b>).</li>"
    "<li>Refresh your address to see the old version back.</li></ol>",
    '<div class="callout"><b class="t">Good to know</b><p>Going back does not delete your newer version. You can switch forward again later.</p></div>',
    "<h2>Add a secret setting</h2>",
    "<p>Some sites need a private value, such as a password for another service. Never write it into your files. In your project settings, add it as an <b>environment variable</b>. DevHub keeps these values encrypted. Then deploy again so the site picks them up.</p>",
    '<div class="pager"><a href="address.html">← Your address</a><a href="help.html">Help →</a></div>',
]) + "</article>"

BODY["help.html"] = "<article>" + "".join([
    "<h2>The usual problems</h2>",
    "<table><thead><tr><th>What you see</th><th>Why</th><th>What to do</th></tr></thead><tbody>"
    "<tr><td>My site shows the old version</td><td>The change was not saved to the main branch, or the build is still running.</td><td>Check the project says <b>ready</b>, then refresh. Try a hard refresh (hold Shift and press reload).</td></tr>"
    "<tr><td>I see a page that says not found</td><td>The folder has no file called <code>index.html</code>, or it is in a sub-folder.</td><td>Put <code>index.html</code> at the top of the folder, then deploy again.</td></tr>"
    "<tr><td>The page is there but has no colours or pictures</td><td>The files link to each other with the wrong paths.</td><td>Use short links such as <code>styles.css</code> instead of ones that start with <code>/</code>.</td></tr>"
    "<tr><td>The name is already taken</td><td>Names are unique in your team.</td><td>Choose a different project name.</td></tr>"
    "<tr><td>My own domain does not work yet</td><td>The change at your registrar has not spread yet, or a line is wrong.</td><td>Wait a while and try again. Compare the lines DevHub showed with the ones at your registrar. The <code>.couchflare.app</code> address works meanwhile.</td></tr>"
    "<tr><td>The build says <b>error</b></td><td>DevHub could not publish your files.</td><td>Open the build log on the project. The last lines say what went wrong. Fix that and deploy again.</td></tr>"
    "<tr><td>I cannot sign in</td><td>Wrong method or a blocked pop-up.</td><td>Use the same sign-in method you used the first time. Allow pop-ups for dev.autheo.com for wallet sign-in.</td></tr>"
    "</tbody></table>",
    "<h2>Still stuck?</h2>",
    '<ul><li>The full DevHub documentation: <a href="https://autheo-dev-docs.shadw.app/platform/build.html">Build with DevHub</a>.</li>'
    '<li>If you build sites for a living, <a href="checklist.html">the checklist</a> checks a repository in one command.</li></ul>',
    '<div class="pager"><a href="update.html">← Change and undo</a><a href="words.html">Words →</a></div>',
]) + "</article>"

BODY["words.html"] = "<article>" + "".join([
    "<p>Every technical word on this site, in one sentence each.</p>",
    "<table><thead><tr><th>Word</th><th>What it means</th></tr></thead><tbody>"
    "<tr><td><b>DevHub</b></td><td>Autheo's service that puts websites and apps online. You use it at dev.autheo.com.</td></tr>"
    "<tr><td><b>Project</b></td><td>One website on DevHub. It has a name, an address and a history of versions.</td></tr>"
    "<tr><td><b>Deploy</b></td><td>Publish your files so people can visit them.</td></tr>"
    "<tr><td><b>GitHub</b></td><td>A free website that stores folders of files and remembers every change.</td></tr>"
    "<tr><td><b>Repository</b></td><td>A folder of files stored on GitHub. Also called a repo.</td></tr>"
    "<tr><td><b>Branch</b></td><td>A copy of the folder to try changes in. <b>main</b> is the one everyone sees.</td></tr>"
    "<tr><td><b>Preview</b></td><td>A private address to look at a change before it goes live.</td></tr>"
    "<tr><td><b>Production</b></td><td>The live version people actually visit.</td></tr>"
    "<tr><td><b>Build</b></td><td>Getting your files ready to publish. For a simple site there is nothing to do.</td></tr>"
    "<tr><td><b>Rollback / promote</b></td><td>Make an earlier version of your site the live one again.</td></tr>"
    "<tr><td><b>Domain</b></td><td>A name you own, like mybakery.com.</td></tr>"
    "<tr><td><b>Registrar</b></td><td>The company you bought your domain from.</td></tr>"
    "<tr><td><b>DNS</b></td><td>The internet's phone book. It says which computer serves which name.</td></tr>"
    "<tr><td><b>Environment variable</b></td><td>A private setting kept outside your files, such as a password.</td></tr>"
    "<tr><td><b>Static site</b></td><td>A site made of ready files (pages, pictures, styles) with nothing that has to run on the server.</td></tr>"
    "<tr><td><b>API key</b></td><td>A long secret code that lets a program or an AI helper act for you on DevHub.</td></tr>"
    "</tbody></table>",
    '<div class="pager"><a href="help.html">← Help</a><a href="index.html">Home →</a></div>',
]) + "</article>"
