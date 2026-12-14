#!/usr/bin/env python3
"""Generate static MDN-style doc pages. Run from repo root: python3 tools/render-docs.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="color-scheme" content="dark">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>@@TITLE@@ — S8 Docs</title>
  <meta name="description" content="@@DESC@@">
  <link rel="canonical" href="https://stack8.tech@@CANONICAL@@">
  <meta property="og:image" content="https://stack8.tech/og.jpg">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="S8">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="S8 — Build the entire product in Java">
  <meta name="twitter:description" content="The unified JAVA stack. Server, front, databases, and orchestration — already assembled.">
  <meta name="twitter:image" content="https://stack8.tech/og.jpg">
  <meta name="twitter:image:alt" content="S8">
  <link rel="icon" type="image/png" href="/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Open+Sans:wght@400;600;700;800&display=swap">
  <link rel="stylesheet" href="/assets/css/site.css?v=23">
</head>
<body>
  <div id="site-header"></div>
  <div class="docs-shell">
    <aside class="docs-nav" data-docs-nav></aside>
    <div class="docs-main" id="content">
      <div class="docs-wide">
        <article>
@@BODY@@
        </article>
        <nav class="toc" data-toc></nav>
      </div>
    </div>
  </div>
  <div id="site-footer"></div>
  <script src="/assets/js/site.js?v=21"></script>
</body>
</html>
"""


# The S8 release every page under docs/ describes. See RELEASING.md.
S8_VERSION = "1.3.0"


def codebox(filename, lang, src):
    return (
        '<div class="codebox">\n'
        '  <div class="codebox-bar">\n'
        '    <span class="filename">@@FILE@@</span>\n'
        '    <button class="copy" type="button" data-copy>Copy</button>\n'
        '  </div>\n'
        '  <pre data-lang="@@LANG@@"><code class="lang-@@LANG@@">@@SRC@@\n'
        '</code></pre>\n'
        '</div>'
    ).replace("@@FILE@@", filename).replace("@@LANG@@", lang).replace("@@SRC@@", src.strip())


def emit(path, title, desc, canonical, body):
    html = (
        HEAD.replace("@@TITLE@@", title)
        .replace("@@DESC@@", desc)
        .replace("@@CANONICAL@@", canonical)
        .replace("@@BODY@@", body.strip())
        .replace("@@S8_VERSION@@", S8_VERSION)
    )
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", path)


def fill(body, **parts):
    """Replace @@name@@ tokens, so bodies can hold literal braces."""
    for key, value in parts.items():
        body = body.replace("@@" + key + "@@", value)
    return body


emit(
    "docs/index.html",
    "What is S8",
    "S8 is a unified JAVA stack: server, front, databases, and orchestration already assembled.",
    "/docs/",
    """
<p class="crumb"><a href="/docs/">Docs</a></p>
<h1 class="plain">What is S8</h1>
<div class="badge-row">
  <span class="badge badge-api">S8 stack</span>
  <span class="badge">v@@S8_VERSION@@</span>
  <span class="badge">JAVA</span>
</div>
<p class="docs-aligned">All documentation on this site is aligned with <strong>S8 v@@S8_VERSION@@</strong>: every package, signature, and config key shown is the one that release ships.</p>
<p>S8 (Stack8) is a unified JAVA stack. The web server, the front, the databases, and the orchestration are already supplied and tightly assembled. You do not pick a servlet container, then a front framework, then a database product, then an integration layer. You write against one API.</p>
<p>The stack abstracts the low-level webapp machinery: HTTP/2 and TLS, request mapping, the thread model, databases, and the front/back API.</p>
<div class="intent">
  <strong>Mission</strong>
  Collapse the distance between an idea and a running product. S8 exists so a small team can ship rich SaaS in one language and one process — Spring Boot, four steps ahead.
</div>
<h2 id="how-to-read">How to read these docs</h2>
<p>These pages are written for humans <em>and</em> for AI coding agents. Signatures, intents, and stub examples sit next to each other on purpose. Agents should start at <a href="/llms.txt"><code>/llms.txt</code></a>.</p>
<h2 id="three-parts">Three parts describe the whole stack</h2>
<ul>
  <li><a href="/docs/api/"><strong>S8-API</strong></a> — everything you need to code against S8, in one module: <code>com.s8.api</code>.</li>
  <li><a href="/docs/modules/"><strong>Modules</strong></a> — <code>com.s8.api.meta</code>: the static <code>MODULE</code> field, web sources, codebase vs stack.</li>
  <li><a href="/docs/build/"><strong>S8-tools</strong></a> — how <code>build.properties</code> and <code>s8-tools compile</code> publish the stack.</li>
</ul>
<h2 id="runtime-shape">Runtime shape</h2>
<p>A typical process boots an <code>S8WebServer</code>, registers an <code>S8BootMethod</code> on <code>/</code>, and from then on every request is a fresh <a href="/docs/api/s8-sync-flow.html"><code>S8SyncFlow</code></a> running on a virtual thread. The flow is the gateway: <code>front()</code>, <code>tables()</code>, <code>spaces()</code>, <code>repositories()</code>, <code>mail()</code>, <code>delegate()</code>, <code>refresh()</code>. The log is one static away: <a href="/docs/api/log.html"><code>S8.LOG</code></a>.</p>
""",
)

emit(
    "docs/api/index.html",
    "S8 API overview",
    "Map of the S8 public API in com.s8.api.",
    "/docs/api/",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / API</p>
<h1 class="plain">API overview</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api</span>
  <span class="badge">target S8/S8-API</span>
</div>
<p>All application code talks to S8 through <code>com.s8.api</code>. It is an API-only module with no dependency: interfaces, annotations, and request types. Implementations arrive via <code>ServiceLoader</code>.</p>
<div class="note">
  <strong>Current names</strong>
  The module is <code>com.s8.api</code> (it was <code>com.s8.meta.api</code>). <code>createWebServer</code> takes <code>(configPathname, setup)</code> — the boot-layer class argument is gone. Module types moved into <code>com.s8.api.meta</code>, and the log is <code>S8.LOG</code>. Older comments may still say <code>S8AsyncFlow</code> or <code>S8.FACTORY</code>. Prefer the signatures on these pages.
</div>
<h2 id="packages">Packages</h2>
<dl class="deflist">
  <dt><a href="/docs/api/s8.html">com.s8.api</a></dt>
  <dd>Façade <code>S8</code> holding the log and the SPI factories.</dd>
  <dt><a href="/docs/api/server.html">com.s8.api.server</a></dt>
  <dd>Web server factory, server, boot method, parameters.</dd>
  <dt><a href="/docs/api/s8-sync-flow.html">com.s8.api.flow</a></dt>
  <dd>The orchestration flow, user, task profiles, delegation, exceptions.</dd>
  <dt><a href="/docs/api/front.html">com.s8.api.front</a></dt>
  <dd>Remote UI graph: session, objects, vertices, inbound/outbound.</dd>
  <dt><a href="/docs/api/tables.html">com.s8.api.flow.table</a></dt>
  <dd>Flash key/value tables of <code>RowS8Object</code>.</dd>
  <dt><a href="/docs/api/spaces.html">com.s8.api.flow.space</a></dt>
  <dd>Object-graph spaces, accessed through a handler.</dd>
  <dt><a href="/docs/api/repositories.html">com.s8.api.flow.repository</a></dt>
  <dd>Git-like object repositories.</dd>
  <dt><a href="/docs/api/mail.html">com.s8.api.flow.mail</a></dt>
  <dd>Outbound mail through the flow.</dd>
  <dt><a href="/docs/api/log.html">com.s8.api.log</a></dt>
  <dd><code>S8Log</code> and the eight entry natures.</dd>
  <dt><a href="/docs/api/annotations.html">com.s8.api.annotations</a></dt>
  <dd><code>@S8ObjectType</code>, <code>@S8Field</code>, <code>@S8Method</code>, <code>@S8RowType</code>.</dd>
  <dt><a href="/docs/api/serial.html">com.s8.api.serial / com.s8.api.bytes</a></dt>
  <dd>Binary protocol, prototypes, typed inflows/outflows.</dd>
  <dt><a href="/docs/api/scripts.html">com.s8.api.script</a></dt>
  <dd>Dev-ops scripts against a live flow.</dd>
  <dt><a href="/docs/modules/s8-module.html">com.s8.api.meta</a></dt>
  <dd><code>S8Module</code>, its factory, parameters, codebase, and grade.</dd>
</dl>
<h2 id="typical-flow">Typical call shape</h2>
@@code@@
<p>See <a href="/learn/">Your first app</a> for a walkthrough.</p>
""",
        code=codebox(
            "shape.txt",
            "java",
            """
// boot
S8.WEB_SERVER_FACTORY.createWebServer(config, params ->
    params.addBootMethod("/", flow -> { /* live S8SyncFlow */ }));

// inside boot / inbound handler
flow.front();
flow.tables();
flow.spaces();
flow.repositories();
flow.refresh();
""",
        ),
    ),
)

emit(
    "docs/api/s8.html",
    "S8",
    "S8 is the static ServiceLoader façade for the log, the module factory, the web server and the script runner.",
    "/docs/api/s8.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / S8</p>
<h1>S8</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.S8</span>
  <span class="badge">SPI façade</span>
</div>
<p><code>S8</code> is the static entry into the stack. It does not construct anything itself. It loads the first implementation of each service found on the module path.</p>
<h2 id="static-fields">Static fields</h2>
<dl class="deflist">
  <dt>LOG</dt>
  <dd>Loaded <a href="/docs/api/log.html"><code>S8Log</code></a>. <span class="sig">public final static S8Log LOG</span></dd>
  <dt>MODULE_FACTORY</dt>
  <dd>Loaded <code>S8ModuleFactory</code>, used to declare a module's static <a href="/docs/modules/s8-module.html"><code>MODULE</code></a> field. <span class="sig">public final static S8ModuleFactory MODULE_FACTORY</span></dd>
  <dt>WEB_SERVER_FACTORY</dt>
  <dd>Loaded <code>S8WebServerFactory</code>. <span class="sig">public final static S8WebServerFactory WEB_SERVER_FACTORY</span></dd>
  <dt>SCRIPT_RUNNER_FACTORY</dt>
  <dd>Loaded <code>S8ScriptRunnerFactory</code>. <span class="sig">public final static S8ScriptRunnerFactory SCRIPT_RUNNER_FACTORY</span></dd>
</dl>
<h2 id="failure">Failure mode</h2>
<p>If an implementation is missing from the module path, static initialization throws <code>IllegalStateException</code>. The stock providers are Aluminium for modules and the log, Xenon for the web server, and Krypton for scripts.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> Keep application code free of implementation types. Depend on <code>com.s8.api</code>; let the runtime plug the server underneath.</div>
""",
        code=codebox(
            "usage.java",
            "java",
            """
S8WebServer server = S8.WEB_SERVER_FACTORY.createWebServer(
    "/path/to/app-config.xml",
    params -> params.addBootMethod(S8BootMethod.MAIN_BOOT_PAGE, AppBoot.INSTANCE));
server.start();
""",
        ),
    ),
)

emit(
    "docs/api/s8-sync-flow.html",
    "S8SyncFlow",
    "S8SyncFlow is the main orchestration flow of the S8 stack. Fresh, short-lived, virtual-threaded.",
    "/docs/api/s8-sync-flow.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / S8SyncFlow</p>
<h1>S8SyncFlow</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.flow</span>
  <span class="badge">interface</span>
</div>
<p>The main orchestration flow of the S8 stack. A flow lives for one request or one script. Fresh flows are provided continuously by the system.</p>
<div class="warn">
  <strong>Do not reuse, store, or cache a flow.</strong>
  Anything other than live use during the current request or script is unsupported.
</div>
<p>Flows always run inside virtual threads. Write plain Java; it will run safely at high performance.</p>
<h2 id="constants">Constants</h2>
<dl class="deflist">
  <dt>CREATE_SPACE_IF_NOT_PRESENT</dt><dd><span class="sig">static final long · Bool64.BIT02</span></dd>
  <dt>SAVE_IMMEDIATELY_AFTER</dt><dd><span class="sig">static final long · Bool64.BIT03</span></dd>
  <dt>SHOULD_NOT_OVERRIDE</dt><dd><span class="sig">static final long · Bool64.BIT04</span></dd>
  <dt>HEAD_VERSION</dt><dd>HEAD tag for a repository. <span class="sig">static final long HEAD_VERSION = -0x62L</span></dd>
</dl>
<h2 id="identity">Identity</h2>
<dl class="deflist">
  <dt>getMe()</dt><dd>Return the flow owner. <span class="sig">S8User getMe()</span></dd>
  <dt>setMe(user)</dt><dd>Define the flow owner. <span class="sig">void setMe(S8User user)</span></dd>
  <dt>getMySpaceId()</dt><dd>Personal space id of the current user, or <code>null</code>. <span class="sig">default String getMySpaceId()</span></dd>
</dl>
<p><code>S8User</code> is two methods: <code>getUsername()</code> and <code>getPersonalSpaceId()</code>.</p>
<h2 id="gateways">Gateways</h2>
<dl class="deflist">
  <dt>front()</dt><dd>Web front when present. <span class="sig">S8FrontSession front()</span></dd>
  <dt>tables()</dt><dd>Flash persistency. <span class="sig">TablesDB tables()</span></dd>
  <dt>spaces()</dt><dd>Object-graph spaces. <span class="sig">SpacesDB spaces()</span></dd>
  <dt>repositories()</dt><dd>Git-like object repositories. <span class="sig">RepositoriesDB repositories()</span></dd>
  <dt>mail()</dt><dd>Mail manager. <span class="sig">MailManager mail() throws S8FlowException</span></dd>
  <dt>delegate()</dt><dd>Offload heavy work. <span class="sig">DelegatedRunner delegate()</span></dd>
</dl>
<h2 id="delegation">Delegation</h2>
<p><code>DelegatedRunner</code> runs a block away from the flow, on the resource that fits an <code>S8DelegatedProfile</code>: <code>FX0</code>…<code>FX7</code> by expected duration (under 2 ms up to about an hour), <code>IO_SSD</code>, <code>IO_LOCAL_DISK</code>, <code>IO_DATA_LAKE</code>, <code>FILE_WATCHING</code>, and the two <code>WEB_REQUEST_*</code> profiles.</p>
<dl class="deflist">
  <dt>runBlock(profile, block)</dt><dd>Run a block that returns nothing. <span class="sig">&lt;E extends Exception&gt; void runBlock(S8DelegatedProfile, S8DelegatedBlock&lt;E&gt;) throws E, S8FlowException</span></dd>
  <dt>runFunc(profile, func)</dt><dd>Run a block and get its result back. <span class="sig">&lt;S, E extends Exception&gt; S runFunc(S8DelegatedProfile, S8DelegatedFunc&lt;S&gt;) throws E, S8FlowException</span></dd>
</dl>
<p><code>S8TaskProfile</code> is the same <code>FX0</code>…<code>FX7</code> scale with a <code>latency</code> in milliseconds. <a href="/docs/api/spaces.html"><code>SpacesDB.accessSpace</code></a> takes one.</p>
<h2 id="io">I/O on the flow</h2>
<dl class="deflist">
  <dt>sendResponse(request)</dt><dd>Send an external response: headers and a text or byte body, composed through <code>ExtResponseBuilder</code>. <span class="sig">void sendResponse(SendExtResponseS8Request) throws S8FlowException</span></dd>
  <dt>deliver(load, generator)</dt><dd>Deliver a generated web resource (<code>S8WebResource</code>: a MIME type and bytes). <span class="sig">void deliver(int load, S8WebResourceGenerator) throws S8FlowException</span></dd>
  <dt>refresh()</dt><dd>Push the current front delta to the browser. Call after mutating outbound fields. Inbound lambdas call it for you. <span class="sig">void refresh() throws S8FlowException</span></dd>
</dl>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> If a feature of the stack exists, it is reached from the flow — not from a second client library.</div>
""",
        code=codebox(
            "boot.java",
            "java",
            """
@Override
public void boot(S8SyncFlow flow) throws Exception {
  flow.setMe(currentUser);
  HomeScreen screen = new HomeScreen(flow.front());
  screen.vertex.expose(0);

  String report = flow.delegate().runFunc(
      S8DelegatedProfile.FX3, () -> buildReport());
  screen.setTitle(report);

  flow.refresh();
}
""",
        ),
    ),
)

emit(
    "docs/api/server.html",
    "Server and boot",
    "S8WebServer, S8WebServerFactory, S8BootMethod — how an S8 process starts.",
    "/docs/api/server.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Server</p>
<h1 class="plain">Server &amp; boot</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.server</span></div>
<p>An S8 process is a web server plus the boot methods that paint the first screens. The factory builds the server from an XML config path and a parameter setter. Validate that XML against <a href="/schema.xsd"><code>schema.xsd</code></a>.</p>
<h2 id="boot-method">S8BootMethod</h2>
<p>A functional interface. The constant <code>MAIN_BOOT_PAGE</code> is <code>"/"</code>.</p>
<dl class="deflist">
  <dt>boot(flow)</dt>
  <dd>Called with a fresh flow when that path is hit. <span class="sig">void boot(S8SyncFlow flow) throws Exception</span></dd>
</dl>
<h2 id="factory">S8WebServerFactory</h2>
<p>Created for you as <code>S8.WEB_SERVER_FACTORY</code>.</p>
<dl class="deflist">
  <dt>createWebServer(configPathname, setup)</dt>
  <dd>Build a server. <span class="sig">S8WebServer createWebServer(String configPathname, S8WebServerSetup setup) throws S8BuildException, Exception</span></dd>
</dl>
<div class="note"><strong>Changed</strong> The former middle argument, the boot-layer origin class, has been removed. Drop <code>LaunchServer.class</code> from old call sites.</div>
<h2 id="server">S8WebServer</h2>
<dl class="deflist">
  <dt>start()</dt>
  <dd>Bind and run. <span class="sig">void start() throws Exception</span></dd>
</dl>
<p>To stop a local server from the shell, use <a href="/docs/build/"><code>s8-tools stop</code></a>.</p>
<h2 id="parameters">Parameters</h2>
<p><code>S8WebServerSetup</code> is a functional interface: <code>run(S8WebServerParameters parameters)</code>. Inside it, <code>addBootMethod(String path, S8BootMethod method)</code> registers a boot handler. Multiple paths are allowed; <code>/</code> is the home screen.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> Boot methods replace both a router and a first-paint controller. After boot, inbound front methods keep the app alive.</div>
""",
        code=codebox(
            "LaunchServer.java",
            "java",
            """
import com.s8.api.S8;
import com.s8.api.server.S8BootMethod;
import com.s8.api.server.S8WebServer;

public class LaunchServer {
  public static void main(String[] args) throws Exception {
    S8WebServer server = S8.WEB_SERVER_FACTORY.createWebServer(
        "/path/to/app-config.xml",
        params -> params.addBootMethod(S8BootMethod.MAIN_BOOT_PAGE, AppBoot.INSTANCE));
    server.start();
  }
}
""",
        ),
    ),
)

emit(
    "docs/api/front.html",
    "Front",
    "S8FrontSession, S8FrontObject, S8FrontVertex — the browser as a remote screen.",
    "/docs/api/front.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Front</p>
<h1 class="plain">Front</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.front</span></div>
<p>The front is a native-style UI API whose objects are transmitted and rendered in the distant browser. You create objects on the server. The stack mirrors each one as a JavaScript object on the screen.</p>
<h2 id="session">S8FrontSession</h2>
<dl class="deflist">
  <dt>createVertex(typeName, object)</dt>
  <dd>Called for you from the <code>S8FrontObject</code> constructor. <span class="sig">S8FrontVertex createVertex(String typeName, S8FrontObject object)</span></dd>
</dl>
<h2 id="object">S8FrontObject</h2>
<p>Base type of every object that can populate the front. Holds a final <code>vertex</code>.</p>
<dl class="deflist">
  <dt>S8FrontObject(front, typeName)</dt>
  <dd>Creates the vertex and assigns this object to it. <code>typeName</code> is a web path without the <code>.js</code> suffix, for example <code>"/my-app/HomeScreen"</code>. The browser loads <code>typeName + ".js"</code> and takes the named export whose name is the last path segment.</dd>
</dl>
<h2 id="vertex">S8FrontVertex</h2>
<dl class="deflist">
  <dt>expose(slot)</dt>
  <dd>Publish this object into an exposure slot (slot <code>0</code> is the usual root of the page).</dd>
  <dt>outbound()</dt>
  <dd>Server → browser field updates: <code>setBool8Field</code>, <code>setUInt8Field</code>, <code>setFloat64ArrayField</code>, <code>setStringUTF8Field</code>, <code>setObjectField</code>, <code>setObjectListField</code>, <code>setSerializableField</code>.</dd>
  <dt>inbound()</dt>
  <dd>Browser → server method dispatch: <code>setVoidMethod</code>, <code>setStringUTF8Method</code>, <code>setObjectMethod</code>, plus <code>*MethodLambda</code> helpers that auto-<code>refresh()</code>.</dd>
  <dt>providers()</dt>
  <dd>Raw resource providers for generated bytes (images, files): <code>setRawProvider(name, generator)</code>.</dd>
  <dt>getId() / getSession() / getAttachedObject()</dt>
  <dd>Identity of the vertex, its session, and the Java object it carries.</dd>
</dl>
<h2 id="functions-vs-lambdas">Functions vs lambdas</h2>
<p><strong>Functions</strong> receive <code>(S8SyncFlow flow, …)</code> and may throw <code>S8FlowException</code>. You decide when to <code>refresh()</code>.</p>
<p><strong>Lambdas</strong> receive only the argument. The inbound wrapper runs <code>operate</code> then <code>flow.refresh()</code>.</p>
@@code1@@
<h2 id="javascript-side">The JavaScript side</h2>
<p>The field name you pass to <code>outbound()</code> is the contract with the browser, not the Java method name. <code>setStringUTF8Field("title", …)</code> calls <code>S8_set_title(title)</code> on the mirrored object. Two more methods are required on the class: <code>S8_render()</code>, called after the fields of an update have been applied, and <code>S8_dispose()</code>, called when the object is removed. A missing setter fails the type load, with the name of the field in the message.</p>
<table class="params">
  <thead><tr><th>Java call</th><th>The setter receives</th></tr></thead>
  <tbody>
    <tr><td><code>setBool8Field(name, boolean)</code></td><td><code>boolean</code></td></tr>
    <tr><td><code>setUInt8Field</code> / <code>setFloat32Field</code> / <code>setFloat64Field</code></td><td><code>number</code></td></tr>
    <tr><td><code>setFloat64ArrayField(name, double[])</code></td><td><code>Float64Array</code>, or <code>null</code></td></tr>
    <tr><td><code>setStringUTF8Field(name, String)</code></td><td><code>string</code></td></tr>
    <tr><td><code>setStringUTF8ArrayField(name, String[])</code></td><td><code>string[]</code>, or <code>null</code></td></tr>
    <tr><td><code>setObjectField(name, S8FrontObject)</code></td><td>the matching front object, or <code>null</code></td></tr>
    <tr><td><code>setObjectListField(name, list or array)</code></td><td>an array of front objects, or <code>null</code></td></tr>
  </tbody>
</table>
<p>The setter runs on every update of the field, including a repeated value. Calls back to the server use the same string as the inbound registration: <code>this.S8_vertex.runVoid("on-ready")</code> reaches <code>setVoidMethodLambda("on-ready", …)</code>.</p>
@@code2@@
@@code3@@
<div class="intent"><strong>Intent</strong> If you would call a setter on a desktop widget, call it on <code>vertex.outbound()</code>. If you would register a click handler, register it on <code>vertex.inbound()</code>.</div>
""",
        code1=codebox(
            "HomeScreen.java",
            "java",
            """
public class HomeScreen extends S8FrontObject {
  public HomeScreen(S8FrontSession front) {
    super(front, "/my-app/HomeScreen");
    vertex.inbound().setStringUTF8Method("on-submit", (flow, value) -> {
      // full control, including when to refresh
      flow.refresh();
    });
    vertex.inbound().setVoidMethodLambda("on-ready", () -> {
      // operate + auto-refresh
    });
  }
  public void setTitle(String title) {
    vertex.outbound().setStringUTF8Field("title", title);
  }
}
""",
        ),
        code2=codebox(
            "web-sources/HomeScreen.js",
            "js",
            """
// served at /my-app/HomeScreen.js — the export name is the last path segment
export class HomeScreen extends NeObject {
  S8_set_title(title) { this.title = title; }
  S8_render() { /* fields of this update are applied */ }
  S8_dispose() { /* the object was removed */ }
  ready() { this.S8_vertex.runVoid("on-ready"); }
}
""",
        ),
        code3=codebox(
            "types.java",
            "java",
            """
// Function interfaces live under com.s8.api.front.functions.*
// Lambda interfaces live under com.s8.api.front.lambdas.*
// Families: Void, Bool8, UInt8/16/32/64, Int8/16/32/64,
// Float32/64, StringUTF8, matching arrays, Object, ObjectsList.
""",
        ),
    ),
)

emit(
    "docs/api/tables.html",
    "TablesDB",
    "Flash persistency: create a table, put a row, get a row, select rows.",
    "/docs/api/tables.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / TablesDB</p>
<h1>TablesDB</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.flow.table</span>
  <span class="badge">com.s8.api.flow.table.objects</span>
</div>
<p>Flash persistency. Tables hold <code>RowS8Object</code> rows addressed by a string key. Table ids match <code>[a-zA-Z0-9\\-_]+</code>.</p>
<h2 id="methods">Instance methods</h2>
<dl class="deflist">
  <dt>createTable(request)</dt><dd><code>CreateTableS8Request(tableId, isSaveImmediatelyRequired)</code>. <span class="sig">CreateTableS8Response createTable(CreateTableS8Request)</span></dd>
  <dt>getRow(request)</dt><dd>The response carries <code>status</code> and <code>record</code>. <span class="sig">GetRowS8Response getRow(GetRowS8Request)</span></dd>
  <dt>getRow(tableId, rowKey)</dt><dd>Convenience. <span class="sig">default GetRowS8Response getRow(String, String)</span></dd>
  <dt>putRow(request)</dt><dd><code>PutRowS8Request(tableId, row, isOverridingAllowed, isImmediateHDWriteRequired)</code>. <span class="sig">PutRowS8Response putRow(PutRowS8Request)</span></dd>
  <dt>selectRows(request)</dt><dd><code>SelectRowsS8Request(tableId, filter, maxNbOfResults)</code> with an <code>S8Filter&lt;T&gt;</code>; the response carries <code>objects</code>. <span class="sig">&lt;T extends RowS8Object&gt; SelectRowsS8Response&lt;T&gt; selectRows(SelectRowsS8Request&lt;T&gt;)</span></dd>
</dl>
<h2 id="status">TableS8Status</h2>
<p>Every table response carries one <code>TableS8Status</code>. It replaces the per-response <code>Status</code> enums. <code>status.hasSucceed</code> is true only for <code>OK</code>.</p>
<p><code>OK</code>, <code>TABLE_ALREADY_EXISTS</code>, <code>TABLE_DOES_NOT_EXIST</code>, <code>ID_CONFLICT</code>, <code>TABLE_DB_NOT_SET_UP</code>, <code>TABLE_DB_HAS_NOT_BEEN_SET_UP</code>, <code>INTERNAL_ERROR</code>.</p>
<h2 id="row">RowS8Object</h2>
<p>Abstract row, in <code>com.s8.api.flow.table.objects</code>. Final <code>S8_key</code>. Annotate the class with <code>@S8RowType(name=…)</code> and declare it on the module with <a href="/docs/modules/s8-module.html"><code>addRowClasses</code></a>. Row type names are a storage contract: evolve by introducing a new type and migrating, not by silently reshaping the old one.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> Use tables when you want key/value speed with typed Java objects and optional in-process filters — not when you need a versioned graph (that is spaces / repositories).</div>
""",
        code=codebox(
            "users.java",
            "java",
            """
@S8RowType(name = "user-v1")
public class UserRow extends RowS8Object {
  public String email;
  public UserRow(String id) { super(id); }
}

TablesDB db = flow.tables();
db.createTable(new CreateTableS8Request("users", true));
UserRow row = new UserRow("u-42");
row.email = "ada@stack8.tech";
db.putRow(new PutRowS8Request("users", row, true, true));
GetRowS8Response got = db.getRow("users", "u-42");
if (got.status == TableS8Status.OK) {
  UserRow u = (UserRow) got.record;
}

SelectRowsS8Response<UserRow> some = db.selectRows(
    new SelectRowsS8Request<UserRow>("users", u -> u.email.endsWith("@stack8.tech"), 64));
""",
        ),
    ),
)

emit(
    "docs/api/spaces.html",
    "SpacesDB",
    "Spaces are shells for object graphs: logical unit, storage unit, version unit. Access runs through a handler.",
    "/docs/api/spaces.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / SpacesDB</p>
<h1>SpacesDB</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.flow.space</span>
  <span class="badge">com.s8.api.flow.space.objects</span>
</div>
<p>A space is a shell around an object graph: logical unit, synchronization unit, storage unit, version unit, encapsulation. Nodes that extend <code>SpaceS8Object</code> are the graph the runtime tracks.</p>
<h2 id="methods">Instance methods</h2>
<dl class="deflist">
  <dt>createSpace(request)</dt><dd><code>CreateSpaceS8Request(spaceId, exposure, options)</code>. <span class="sig">CreateSpaceS8Response createSpace(CreateSpaceS8Request)</span></dd>
  <dt>exposeSpace(request)</dt><dd>Change what a space exposes: <code>ExposeSpaceS8Request(spaceId, exposure, options)</code>. <span class="sig">ExposeSpaceS8Response exposeSpace(ExposeSpaceS8Request)</span></dd>
  <dt>accessSpace(request)</dt><dd><code>AccessSpaceS8Request(spaceId, taskProfile, handler, options)</code>. <span class="sig">AccessSpaceS8Response accessSpace(AccessSpaceS8Request)</span></dd>
  <dt>accessSpace(id, taskProfile, handler, options)</dt><dd>Convenience. <span class="sig">default AccessSpaceS8Response accessSpace(String, S8TaskProfile, SpaceS8Handler, long)</span></dd>
  <dt>accessSpace(id, taskProfile, handler)</dt><dd>Convenience, no option. <span class="sig">default AccessSpaceS8Response accessSpace(String, S8TaskProfile, SpaceS8Handler)</span></dd>
</dl>
<h2 id="handler">Access runs through a handler</h2>
<div class="note"><strong>Changed</strong> <code>accessSpace</code> no longer hands the exposure back in the response. You pass a <code>SpaceS8Handler</code>, and the DB calls it with the space's own objects.</div>
<p><code>SpaceS8Handler</code> is a functional interface: <code>handle(Object[] objects)</code>. Read and change the objects inside the handler and nowhere else; keep nothing of them afterwards. The <code>S8TaskProfile</code> (<code>FX0</code>…<code>FX7</code>) tells the DB how long the handler is expected to take.</p>
<h2 id="options-status">Options, status, version</h2>
<p>Options are a <code>long</code> of bit flags. <code>SpaceS8Options.WRITE_CHANGES_IMMEDIATELY_AFTER</code> writes the changes to disk as soon as the request completes; <code>0L</code> leaves the write to the DB.</p>
<p>All three responses carry a <code>SpaceS8Status</code> and the <code>version</code> of the space: <code>OK</code>, <code>INVALID_SPACE_ID</code>, <code>SPACE_ID_CONFLICT</code>, <code>SPACE_DOES_NOT_EXIST</code>, <code>DB_NOT_SET_UP</code>, <code>HANDLER_FAILED</code>, <code>INTERNAL_ERROR</code>.</p>
<h2 id="objects">SpaceS8Object / SpaceS8Vertex</h2>
<p>Base space object holds <code>S8_vertex</code>. Report field updates with <code>reportFieldUpdate(fieldName)</code> or <code>reportFieldUpdates(fieldNames…)</code> so the graph can dirty-track. Declare the classes on the module with <a href="/docs/modules/s8-module.html"><code>addSpaceClasses</code></a>.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> One space ≈ one project, one user workspace, one document. Keep the graph together; do not explode it into unrelated tables.</div>
""",
        code=codebox(
            "space.java",
            "java",
            """
SpacesDB spaces = flow.spaces();

CreateSpaceS8Response created = spaces.createSpace(new CreateSpaceS8Request(
    "space/ada",
    new SpaceS8Object[]{ root },
    SpaceS8Options.WRITE_CHANGES_IMMEDIATELY_AFTER));

AccessSpaceS8Response res = spaces.accessSpace(
    "space/ada", S8TaskProfile.FX0, objects -> {
      Workspace workspace = (Workspace) objects[0];
      workspace.title = "Renamed";
      workspace.reportFieldUpdate("title");
    }, SpaceS8Options.WRITE_CHANGES_IMMEDIATELY_AFTER);

if (res.status == SpaceS8Status.OK) {
  long version = res.version;
}
""",
        ),
    ),
)

emit(
    "docs/api/repositories.html",
    "RepositoriesDB",
    "Git-like object repositories: branches, commits, forks, clones of RepoS8Object graphs.",
    "/docs/api/repositories.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / RepositoriesDB</p>
<h1>RepositoriesDB</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.flow.repository</span>
  <span class="badge">com.s8.api.flow.repository.objects</span>
</div>
<p>Repository DB behaves like a git-saved codebase, but with plain objects instead of files. Addresses, branches, versions, authors, comments.</p>
<h2 id="methods">Instance methods</h2>
<dl class="deflist">
  <dt>createRepository(request)</dt><dd><code>CreateRepositoryS8Request(name, address, info, mainBranchName, objects, initialCommitComment)</code>. The initiator becomes owner of the repository and of its main branch.</dd>
  <dt>getRepository(request) / getBranch(request)</dt><dd>Metadata: <code>S8RepositoryMetadata</code> (name, address, owner, creation date, branches), <code>S8BranchMetadata</code> (head version, fork origin, owner).</dd>
  <dt>forkRepository(request) / forkBranch(request)</dt><dd>Fork the object graph the way you would fork a repo, from a branch at a version.</dd>
  <dt>commitBranch(request)</dt><dd><code>CommitBranchS8Request(address, branchId, objects, author, comment)</code>. Commit a new version of the graph.</dd>
  <dt>cloneBranch(request)</dt><dd><code>CloneBranchS8Request(address, branchId[, version])</code>. Without a version it clones <code>S8SyncFlow.HEAD_VERSION</code>; the response carries <code>objects</code>.</dd>
</dl>
<h2 id="status">Status and version</h2>
<p>Each response has its own nested <code>Status</code> enum. Create, commit, and fork responses also return the <code>version</code> they produced, so every write is addressable afterwards.</p>
<h2 id="objects">RepoS8Object</h2>
<p>Binds <code>_S8_vertex</code> via <code>RepoS8Vertex.FACTORY.createRepoS8Vertex(this)</code>. Use it as the node type of anything you want versioned like source, and declare the classes on the module with <a href="/docs/modules/s8-module.html"><code>addRepoClasses</code></a>.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> When the data <em>is</em> the product — CAD, a document, a model — put it in a repository so history, fork, and clone are native.</div>
""",
        code=codebox(
            "repo.java",
            "java",
            """
RepositoriesDB repos = flow.repositories();
repos.createRepository(new CreateRepositoryS8Request(
    "MyRepo", "repo/ada/demo", "demo", "main",
    new RepoS8Object[]{ root }, "initial commit"));

CommitBranchS8Response commit = repos.commitBranch(new CommitBranchS8Request(
    "repo/ada/demo", "main", new RepoS8Object[]{ root }, "ada", "second pass"));

CloneBranchS8Response clone = repos.cloneBranch(
    new CloneBranchS8Request("repo/ada/demo", "main", commit.version));
if (clone.status == CloneBranchS8Response.Status.OK) {
  Object[] objects = clone.objects;
}
""",
        ),
    ),
)

emit(
    "docs/api/mail.html",
    "Mail",
    "Send HTML mail from an S8SyncFlow through MailManager and S8MailComposer.",
    "/docs/api/mail.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Mail</p>
<h1 class="plain">Mail</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.flow.mail</span></div>
<p>Outbound mail is a flow feature, not a sidecar SMTP client you wire yourself.</p>
<h2 id="manager">MailManager</h2>
<dl class="deflist">
  <dt>sendMail(request)</dt>
  <dd><span class="sig">SendMailS8Response sendMail(SendMailS8Request)</span></dd>
</dl>
<p><code>SendMailS8Request</code> takes <code>(boolean isOutOfFlow, S8MailComposing)</code>. The composing lambda receives an <code>S8MailComposer</code> with fluent HTML helpers: <code>setDisplayedSender</code>, <code>setRecipient</code>, <code>setSubject</code>, <code>html_setWrapperStyle</code>, <code>html_appendBaseElement</code>.</p>
<h2 id="status">Response</h2>
<p><code>SendMailS8Response</code> carries a <code>status</code> and a <code>message</code>: <code>OK</code>, <code>MAIL_REJECTED_BY_OUTGOING_SERVER</code>, <code>MAIL_REJECTED_BY_INCOMING_SERVER</code>, <code>INVALID_COMPOSING</code>, <code>SERVICE_NOT_SET_UP</code>, <code>INTERNAL_ERROR</code>.</p>
<h2 id="example">Example</h2>
@@code@@
""",
        code=codebox(
            "mail.java",
            "java",
            """
SendMailS8Response sent = flow.mail().sendMail(new SendMailS8Request(false, composer -> {
  composer.setDisplayedSender("App")
      .setRecipient("user@example.com")
      .setSubject("Welcome")
      .html_appendBaseElement("p", null, null, "Hello from S8");
}));
if (sent.status != SendMailS8Response.Status.OK) {
  S8.LOG.record(S8LogEntryNature.WARNING, getClass(), flow.getMe(), "mail not sent", sent.message);
}
""",
        ),
    ),
)

emit(
    "docs/api/log.html",
    "Log",
    "S8Log is the stack log, reached as S8.LOG: one record call, eight entry natures.",
    "/docs/api/log.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Log</p>
<h1 class="plain">Log</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.log</span>
  <span class="badge">S8.LOG</span>
</div>
<p>The stack has one log, loaded through <code>ServiceLoader</code> and reached as the static <a href="/docs/api/s8.html"><code>S8.LOG</code></a>. Application code and the stack itself write to the same place.</p>
<h2 id="record">S8Log</h2>
<dl class="deflist">
  <dt>record(nature, issuer, user, event, messages…)</dt>
  <dd>Record an entry, with zero or more message lines. <span class="sig">void record(S8LogEntryNature nature, Class&lt;?&gt; issuer, S8User user, String event, String... messages)</span></dd>
  <dt>record(nature, issuer, user, event, messages)</dt>
  <dd>Same, with a list. <span class="sig">void record(S8LogEntryNature, Class&lt;?&gt;, S8User, String, List&lt;String&gt;)</span></dd>
  <dt>record(nature, issuer, user, event)</dt>
  <dd>No message. <span class="sig">void record(S8LogEntryNature, Class&lt;?&gt;, S8User, String)</span></dd>
  <dt>format(exception) / format(error)</dt>
  <dd>Turn an <code>Exception</code> or an <code>Error</code> into a readable message, stack trace included. <span class="sig">String format(Exception exception)</span></dd>
</dl>
<h2 id="arguments">Arguments</h2>
<table class="params">
  <thead><tr><th>Argument</th><th>Meaning</th></tr></thead>
  <tbody>
    <tr><td><code>nature</code></td><td>The kind of entry. A <code>null</code> nature silently discards the record.</td></tr>
    <tr><td><code>issuer</code></td><td>The class that fires the record, so a log line traces back to the code. Avoid <code>null</code>.</td></tr>
    <tr><td><code>user</code></td><td>The user who ultimately triggered the event. <code>null</code> is fine.</td></tr>
    <tr><td><code>event</code></td><td>A brief description of what happened.</td></tr>
    <tr><td><code>messages</code></td><td>Extra lines, displayed with line breaks in between.</td></tr>
  </tbody>
</table>
<h2 id="natures">S8LogEntryNature</h2>
<table class="params">
  <thead><tr><th>Nature</th><th>Use it for</th></tr></thead>
  <tbody>
    <tr><td><code>TRACE</code></td><td>Very detailed internal steps.</td></tr>
    <tr><td><code>DEBUG</code></td><td>Information for developers.</td></tr>
    <tr><td><code>INFO</code></td><td>Normal progress.</td></tr>
    <tr><td><code>SUCCESS</code></td><td>A step that completed.</td></tr>
    <tr><td><code>WARNING</code></td><td>A problem the run recovered from.</td></tr>
    <tr><td><code>EXCEPTION</code></td><td>A step that failed.</td></tr>
    <tr><td><code>ERROR</code></td><td>A hard fail.</td></tr>
    <tr><td><code>FATAL</code></td><td>The run stopped.</td></tr>
  </tbody>
</table>
<h2 id="where">Where it goes</h2>
<p>The log directory is the <code>log.path</code> key of <a href="/docs/modules/s8-env.html"><code>/etc/s8-conf.properties</code></a>. It defaults to <code>~/logs</code>.</p>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> One call shape for every record. Name the issuing class and the user, and the log answers “who, where, what” without a logging framework to configure.</div>
""",
        code=codebox(
            "log.java",
            "java",
            """
S8.LOG.record(S8LogEntryNature.INFO, getClass(), flow.getMe(), "project opened");

try {
  importFile(path);
}
catch (IOException exception) {
  S8.LOG.record(S8LogEntryNature.EXCEPTION, getClass(), flow.getMe(),
      exception.getMessage(), S8.LOG.format(exception));
}
""",
        ),
    ),
)

emit(
    "docs/api/annotations.html",
    "Annotations",
    "S8ObjectType, S8Field, S8Method, S8RowType, S8Serial — how types are declared to the stack.",
    "/docs/api/annotations.html",
    """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Annotations</p>
<h1 class="plain">Annotations</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.annotations</span></div>
<p>S8 discovers the structure of stored objects from annotations on your types. This is the persistency contract. Front objects need none: their contract is the <a href="/docs/api/front.html">type path and the field names</a>.</p>
<h2 id="catalog">Catalog</h2>
<table class="params">
  <thead><tr><th>Annotation</th><th>Target</th><th>Members</th></tr></thead>
  <tbody>
    <tr><td><code>@S8ObjectType</code></td><td>TYPE</td><td><code>name()</code>, <code>sub()</code></td></tr>
    <tr><td><code>@S8Field</code></td><td>FIELD</td><td><code>name()</code>, <code>export()</code></td></tr>
    <tr><td><code>@S8Getter</code> / <code>@S8Setter</code></td><td>METHOD / FIELD</td><td><code>name()</code> (getter also <code>export</code>)</td></tr>
    <tr><td><code>@S8Method</code></td><td>METHOD</td><td><code>name()</code>, <code>flow()</code>, <code>props()</code>, <code>mask()</code></td></tr>
    <tr><td><code>@S8Param</code></td><td>PARAMETER</td><td><code>name()</code>, <code>flow()</code>, <code>props()</code>, <code>mask()</code></td></tr>
    <tr><td><code>@S8RowType</code></td><td>TYPE</td><td><code>name()</code> — fixed storage; evolve via a new type</td></tr>
    <tr><td><code>@S8Serial</code></td><td>FIELD</td><td>marker</td></tr>
    <tr><td><code>@S8SerialType</code></td><td>TYPE</td><td><code>name()</code>, <code>sub()</code></td></tr>
  </tbody>
</table>
<div class="intent"><strong>Intent</strong> The name you put in the annotation is the wire name. Keep it stable. Rename Java identifiers freely; do not rename wire names without a migration.</div>
""",
)

emit(
    "docs/api/serial.html",
    "Serial and bytes",
    "S8Serializable, S8SerialPrototype, ByteInflow / ByteOutflow — the binary protocol.",
    "/docs/api/serial.html",
    """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Serial</p>
<h1 class="plain">Serial &amp; bytes</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.serial</span>
  <span class="badge">com.s8.api.bytes</span>
</div>
<p>Vertices publish through a typed binary protocol. You implement <code>S8Serializable</code> when you have a value object that must cross the wire with a known prototype.</p>
<h2 id="serializable">S8Serializable</h2>
<dl class="deflist">
  <dt>serialize(outflow)</dt><dd>Write this value.</dd>
  <dt>getSerialPrototype()</dt><dd>The prototype that can read it back.</dd>
  <dt>bytecount()</dt><dd>Encoded size.</dd>
  <dt>deepClone()</dt><dd>Structural clone.</dd>
</dl>
<h2 id="prototype">S8SerialPrototype</h2>
<p><code>deserialize(inflow, bytecount)</code>, <code>hasDelta</code>, <code>getSerialType()</code>, <code>getFrontType()</code>. Prototypes are how polymorphic values pick a factory.</p>
<h2 id="bytes">ByteInflow / ByteOutflow</h2>
<p>Typed binary codec: UInt7x, Bool8 codes, arrays and strings length-prefixed with UInt32, and so on. <code>Bool64</code> exposes bit constants <code>BIT00…</code> used as request flags. <code>MemoryFootprint</code> accounts instance/ref/entry/byte cost.</p>
<div class="intent"><strong>Intent</strong> You rarely call the codec directly. You feel it as compact deltas on the front and as versionable object graphs in repositories.</div>
""",
)

emit(
    "docs/api/scripts.html",
    "Scripts",
    "S8Script and S8ScriptRunner — devops against a live flow.",
    "/docs/api/scripts.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/api/">API</a> / Scripts</p>
<h1 class="plain">Scripts</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.script</span></div>
<p>Scripts are for devops: correct a database entry by hand, seed a service with presets, run a one-shot migration. They receive the same <code>S8SyncFlow</code> as a web request, without a front.</p>
<h2 id="types">Types</h2>
<dl class="deflist">
  <dt>S8Script.run(flow)</dt><dd><span class="sig">void run(S8SyncFlow flow) throws S8FlowException</span></dd>
  <dt>S8ScriptRunner.run(user, script)</dt><dd>Execute as a given user. <span class="sig">void run(S8User user, S8Script script) throws S8BuildException, Exception</span></dd>
  <dt>S8ScriptRunnerFactory.createScriptRunner(configPathname, bootLayerOrigin)</dt><dd>Loaded as <code>S8.SCRIPT_RUNNER_FACTORY</code>. Unlike <code>createWebServer</code>, the script runner still takes the boot-layer origin class.</dd>
</dl>
<h2 id="example">Example</h2>
@@code@@
<div class="intent"><strong>Intent</strong> Prefer a script over a throwaway SQL console. The types, annotations, and access control are the same as production.</div>
""",
        code=codebox(
            "seed.java",
            "java",
            """
S8ScriptRunner runner = S8.SCRIPT_RUNNER_FACTORY.createScriptRunner(
    "/path/to/config.xml", Seed.class);
runner.run(adminUser, flow -> {
  flow.tables().getRow("users", "u-1");
});
""",
        ),
    ),
)

emit(
    "docs/modules/index.html",
    "Module system",
    "S8 modules are siblings under a root: the codebase tree you edit, the stack tree you run.",
    "/docs/modules/",
    """
<p class="crumb"><a href="/docs/">Docs</a> / Modules</p>
<h1 class="plain">Module system</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.api.meta</span></div>
<p>S8 modules do not nest. Each one is named by a target such as <code>S8/S8-API</code>, and lives at <code>&lt;root&gt;/&lt;target&gt;</code>. There are two roots: the codebase, a tree of git checkouts, and the stack, the published tree of jars.</p>
<h2 id="layout">Layout</h2>
<p>Typical checkout at <code>{codebase.root}/{target}/</code>:</p>
<table class="params">
  <thead><tr><th>Path</th><th>Role</th></tr></thead>
  <tbody>
    <tr><td><code>sources/</code></td><td>Java sources and <code>module-info.java</code></td></tr>
    <tr><td><code>build.properties</code></td><td>Identity and dependencies</td></tr>
    <tr><td><code>web-sources/</code></td><td>Front JS/CSS (optional), published as <code>web-classes/</code></td></tr>
    <tr><td><code>static-assets/</code></td><td>Static/service assets (optional)</td></tr>
    <tr><td><code>demos/</code>, <code>tools/</code>, <code>dev-ops/</code></td><td>Extra Java folded in at compile</td></tr>
    <tr><td><code>guidelines/</code>, <code>cli/</code></td><td>Copied to the stack when present</td></tr>
    <tr><td><code>forge/</code></td><td>Build scratch</td></tr>
  </tbody>
</table>
<h2 id="wiring">Required wiring</h2>
<ol>
  <li>A root class with <code>public static final S8Module MODULE</code>, created by <code>S8.MODULE_FACTORY</code>.</li>
  <li><code>module-info.java</code> annotated <code>@S8ModuleDescriptor(def = RootClass.class)</code>.</li>
  <li><a href="/docs/build/properties.html"><code>build.properties</code></a>.</li>
</ol>
<h2 id="resolution">Codebase or stack</h2>
<p>No setting selects the mode. At runtime the location of the loaded class is compared with the two roots: a class under <code>codebase.root</code> runs in codebase mode and serves <code>web-sources</code>; a class under <code>stack.root</code> runs in stack mode and serves <code>web-classes</code>.</p>
<p>Continue with <a href="/docs/modules/s8-module.html">S8Module</a> and <a href="/docs/modules/s8-env.html">Environment &amp; modes</a>.</p>
""",
)

emit(
    "docs/modules/s8-module.html",
    "S8Module",
    "Runtime façade for an S8 module: target, web sources, assets, codebase, grade.",
    "/docs/modules/s8-module.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/modules/">Modules</a> / S8Module</p>
<h1>S8Module</h1>
<div class="badge-row">
  <span class="badge badge-api">com.s8.api.meta.S8Module</span>
  <span class="badge">interface</span>
</div>
<p>Runtime façade of a module. It is now an interface of the API: you no longer call a constructor, you ask <code>S8.MODULE_FACTORY</code> for it, once, as a static <code>MODULE</code> field on the module's root class. The factory runs an <code>S8ModuleParamsSetter</code> so you can declare web sources, assets, and the classes your databases store.</p>
<h2 id="factory">S8ModuleFactory</h2>
<dl class="deflist">
  <dt>create(target, rootClass, setter)</dt>
  <dd><code>target</code> is the module path under the root, e.g. <code>"S8/S8-pkgs-ui-carbide"</code>. <span class="sig">S8Module create(String target, Class&lt;?&gt; rootClass, S8ModuleParamsSetter setter)</span></dd>
</dl>
<h2 id="parameters">S8ModuleParameters</h2>
<dl class="deflist">
  <dt>declareWebSources()</dt><dd>Enable <code>web-sources</code> / <code>web-classes</code> resolution.</dd>
  <dt>setWebAssets(rootPathname) / setSvcAssets() / setSvcAssets(localPathname)</dt><dd>Asset roots.</dd>
  <dt>showWebSourcesLoading() / showWebAssetsLoading()</dt><dd>Print what is loaded at boot.</dd>
  <dt>addRowClasses / addSpaceClasses / addRepoClasses</dt><dd>Populate the <code>S8Codebase</code> with the <code>RowS8Object</code>, <code>SpaceS8Object</code>, and <code>RepoS8Object</code> classes of the module. Each has a single-class form: <code>addRowClass</code>, <code>addSpaceClass</code>, <code>addRepoClass</code>.</dd>
</dl>
<h2 id="methods">Instance methods</h2>
<dl class="deflist">
  <dt>getTarget()</dt><dd>The name used for pathnames and jar naming.</dd>
  <dt>getStackPath()</dt><dd>Where the module lives on disk.</dd>
  <dt>hasWebSources() / getWebSources()</dt><dd><code>S8WebSources</code>: the local path, <code>web-sources</code> in the codebase and <code>web-classes</code> in the stack.</dd>
  <dt>hasWebAssets() / getWebAssets()</dt><dd><code>S8WebAssets</code>: the local path of the web assets.</dd>
  <dt>hasStaticAssets() / getStaticAssetsLocalPath()</dt><dd>Static assets, <code>static-assets</code> by default.</dd>
  <dt>getCodebase()</dt><dd>The declared row, space, and repo classes.</dd>
  <dt>getGrade()</dt><dd><code>S8Grade</code>: <code>DEVELOPMENT</code> (no caching), <code>TESTING</code>, <code>PRODUCTION</code>, <code>LEGACY</code>, or <code>UNKNOWN</code>.</dd>
</dl>
<h2 id="example">Example</h2>
@@code1@@
@@code2@@
<div class="intent"><strong>Intent</strong> The Java module and the S8 module are cousins. JPMS exports types; <code>S8Module</code> knows where the files live on disk in the codebase and in the stack.</div>
""",
        code1=codebox(
            "S8PkgsUiCarbide.java",
            "java",
            """
public class S8PkgsUiCarbide {
  public final static S8Module MODULE = S8.MODULE_FACTORY.create(
      "S8/S8-pkgs-ui-carbide",
      S8PkgsUiCarbide.class,
      params -> {
        params.declareWebSources();
      });
}
""",
        ),
        code2=codebox(
            "module-info.java",
            "java",
            """
@S8ModuleDescriptor(def = S8PkgsUiCarbide.class)
module com.s8.pkgs.ui.carbide {
  exports com.s8.pkgs.ui.carbide;
  requires transitive com.s8.api;
}
""",
        ),
    ),
)

emit(
    "docs/modules/s8-env.html",
    "Environment and modes",
    "/etc/s8-conf.properties: JAVA_HOME, codebase.root, stack.root, log.path — and the codebase / stack modes.",
    "/docs/modules/s8-env.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/modules/">Modules</a> / Environment</p>
<h1 class="plain">Environment &amp; modes</h1>
<div class="badge-row"><span class="badge badge-api">/etc/s8-conf.properties</span></div>
<p>One machine file names the JDK and the two roots every module path is resolved against. <code>s8-tools</code> and the running stack read the same file.</p>
<h2 id="conf">Machine config</h2>
@@code@@
<table class="params">
  <thead><tr><th>Key</th><th>Meaning</th></tr></thead>
  <tbody>
    <tr><td><code>JAVA_HOME</code></td><td>The JDK used to compile and to run.</td></tr>
    <tr><td><code>codebase.root</code></td><td>The checkout tree. A module target such as <code>S8/S8-API</code> is <code>&lt;root&gt;/&lt;target&gt;</code>.</td></tr>
    <tr><td><code>stack.root</code></td><td>The published tree: jars, <code>web-classes</code>, launch scripts.</td></tr>
    <tr><td><code>log.path</code></td><td>Where <a href="/docs/api/log.html"><code>S8.LOG</code></a> writes. Defaults to <code>~/logs</code>.</td></tr>
  </tbody>
</table>
<div class="note"><strong>Renamed</strong> The roots were <code>dev.stack</code> and <code>prod.stack</code>. They are now <code>codebase.root</code> and <code>stack.root</code>.</div>
<h2 id="mode">Modes</h2>
<ul>
  <li><strong>Codebase</strong> — classes loaded from under <code>codebase.root</code>. Not a jar. Web files are read from <code>web-sources</code>.</li>
  <li><strong>Stack</strong> — classes loaded from under <code>stack.root</code>. A jar. Web files are read from <code>web-classes</code>.</li>
</ul>
<p>There is no <code>mode</code> entry in the file. The mode is deduced from where the module classes were loaded.</p>
<h2 id="grade">Grade</h2>
<p>A module also carries an <code>S8Grade</code>, read from the <code>grade</code> key of its <a href="/docs/build/properties.html"><code>build.properties</code></a>: <code>DEVELOPMENT</code> (no caching), <code>TESTING</code> (no hard caching), <code>PRODUCTION</code>, <code>LEGACY</code> (frozen). The short forms <code>dev</code>, <code>test</code>, and <code>prod</code> are accepted.</p>
<div class="note"><strong>Registry</strong> <code>S8Modules.CENTER</code> exists; lookup methods are currently commented out. The live pattern is <code>SomeClass.MODULE</code>.</div>
""",
        code=codebox(
            "/etc/s8-conf.properties",
            "properties",
            """
JAVA_HOME = /Library/Java/JavaVirtualMachines/temurin-25.jdk/Contents/Home

codebase.root = /Users/you/codebase
stack.root = /Users/you/stack

log.path = ~/logs
""",
        ),
    ),
)

emit(
    "docs/build/index.html",
    "Build system",
    "s8-tools compiles the DAG of modules from the codebase into the stack.",
    "/docs/build/",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / Build</p>
<h1 class="plain">Build system</h1>
<div class="badge-row">
  <span class="badge badge-api">S8-tools</span>
  <span class="badge">com.s8.tools</span>
</div>
<p>Developers work under <code>codebase.root</code>. <code>s8-tools compile</code> walks the dependency DAG, compiles each module with <code>javac --module-path</code> against the jars already published under <code>stack.root</code>, packages the jar, and mirrors web and static assets into the stack.</p>
<h2 id="cli">Command line</h2>
@@code@@
<table class="params">
  <thead><tr><th>Verb</th><th>What it does</th></tr></thead>
  <tbody>
    <tr><td><code>compile [options] &lt;module&gt;…</code></td><td>Build the modules, by target name, and their dependencies. <code>-v</code> prints the build output, <code>-l</code> only builds a module that has never been built.</td></tr>
    <tr><td><code>start &lt;repository&gt; [argument…]</code></td><td>Run <code>&lt;stack.root&gt;/&lt;repository&gt;/_exec.sh</code>, the script written when a module is built with a <code>main</code> class.</td></tr>
    <tr><td><code>stop</code></td><td>Ask the local server to shut down.</td></tr>
  </tbody>
</table>
<h2 id="pipeline">Per-module pipeline</h2>
<ol>
  <li>Working dir = <code>{codebase.root}/{target}</code>.</li>
  <li>Copy <code>sources</code> (and optional <code>demos</code>, <code>tools</code>, <code>dev-ops</code>) into <code>forge/java/{module.java}/</code>.</li>
  <li>Compile: <code>javac --module-path {dependency jars} -d forge/classes --module-source-path forge/java --module {module.java}</code>.</li>
  <li>Jar into <code>{stack.root}/{target}/classes/{last-segment}.jar</code>.</li>
  <li>Copy <code>sources/</code>, <code>web-sources/</code> → <code>web-classes/</code>, and <code>cli/</code>, <code>guidelines/</code>, <code>static-assets/</code> when present.</li>
  <li>Record the git commit in <code>{stack.root}/{target}/_module.properties</code>.</li>
</ol>
<h2 id="freshness">What gets rebuilt</h2>
<p>The module you name is built. A dependency is rebuilt when it has no published build, when its recorded commit does not match the checkout, or when the checkout is dirty.</p>
<div class="warn"><strong>After a compile</strong> A server serves scripts from <code>web-classes</code> and reads them when it boots. After a compile that changes JavaScript or CSS, stop the server, start it again, then hard-reload the browser.</div>
<p>See <a href="/docs/build/properties.html">build.properties</a> and <a href="/docs/build/s8-stack-builder.html">S8StackBuilder</a>.</p>
""",
        code=codebox(
            "shell",
            "properties",
            """
# JAVA_HOME and S8_TOOLS default from /etc/s8-conf.properties
s8-tools compile -v S8/S8-pkgs-ui-aloe
s8-tools start S8/S8-pkgs-ui-aloe
s8-tools stop
""",
        ),
    ),
)

emit(
    "docs/build/properties.html",
    "build.properties",
    "Keys read by s8-tools: module.java, dependencies, main, grade, author, module.web.",
    "/docs/build/properties.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/build/">Build</a> / build.properties</p>
<h1>build.properties</h1>
<div class="badge-row"><span class="badge badge-api">S8-tools</span></div>
<p>The identity of a module. The file lives at <code>{codebase.root}/{target}/build.properties</code> and is loaded by target name.</p>
<h2 id="keys">Keys</h2>
<table class="params">
  <thead><tr><th>Key</th><th>Required</th><th>Meaning</th></tr></thead>
  <tbody>
    <tr><td><code>module.java</code></td><td>yes</td><td>JPMS name (<code>com.s8....</code>). Used as <code>--module</code>.</td></tr>
    <tr><td><code>dependencies</code></td><td>no</td><td>Comma-separated <strong>target names</strong> (e.g. <code>S8/S8-API</code>), not Java names. Split on <code> *, *</code>.</td></tr>
    <tr><td><code>target</code></td><td>convention</td><td>The module path under the root, e.g. <code>S8/S8-pkgs-io-SVG</code>. The loader resolves the path you pass to <code>s8-tools</code>; keep this line equal to it.</td></tr>
    <tr><td><code>main</code></td><td>no</td><td>Fully qualified main class. Produces the <code>_exec.sh</code> launcher used by <code>s8-tools start</code>.</td></tr>
    <tr><td><code>grade</code></td><td>no</td><td><code>DEVELOPMENT</code>, <code>TESTING</code>, <code>PRODUCTION</code>, or <code>LEGACY</code>. See <a href="/docs/modules/s8-env.html#grade">grade</a>.</td></tr>
    <tr><td><code>module.web</code></td><td>no</td><td>Web/logical name.</td></tr>
    <tr><td><code>author</code></td><td>no</td><td>Author of the module.</td></tr>
  </tbody>
</table>
<div class="warn"><strong>Trap</strong> Many files comment “dependencies (by JAVA name)”. The values are target names. And the path case must match the disk exactly: <code>s8/s8-api</code> is rejected with a case-mismatch error.</div>
<h2 id="examples">Examples</h2>
<h3>Leaf</h3>
@@leaf@@
<h3>Typical IO module</h3>
@@io@@
<h3>App with a main</h3>
@@app@@
""",
        leaf=codebox(
            "S8/S8-API/build.properties",
            "properties",
            """
module.java = com.s8.api
#dependencies = <none>
target = S8/S8-API
""",
        ),
        io=codebox(
            "S8/S8-base-io-JSON/build.properties",
            "properties",
            """
module.java = com.s8.base.io.json
dependencies = S8/S8-API
target = S8/S8-base-io-JSON
""",
        ),
        app=codebox(
            "S8/S8-pkgs-ui-aloe/build.properties",
            "properties",
            """
module.java = com.s8.pkgs.ui.aloe
dependencies = \\
  S8/S8-API, \\
  S8/S8-pkgs-ui-carbide, \\
  S8/S8-pkgs-io-SVG
target = S8/S8-pkgs-ui-aloe
main = com.s8.pkgs.ui.aloe.LaunchServer
""",
        ),
    ),
)

emit(
    "docs/build/s8-stack-builder.html",
    "S8StackBuilder",
    "Walk the module DAG and compile with BuildPolicy FORCE or LAZY.",
    "/docs/build/s8-stack-builder.html",
    fill(
        """
<p class="crumb"><a href="/docs/">Docs</a> / <a href="/docs/build/">Build</a> / S8StackBuilder</p>
<h1>S8StackBuilder</h1>
<div class="badge-row"><span class="badge badge-api">com.s8.tools.S8StackBuilder</span></div>
<p>The builder behind <code>s8-tools compile</code>. You pass a context, a policy, and one or more required target names. It queues those modules plus their dependencies and builds until the queue is empty (or 8192 steps, which is treated as a circular-dependency error).</p>
<h2 id="constructor">Constructor</h2>
<dl class="deflist">
  <dt>S8StackBuilder(context, policy, requiredTargetNames…)</dt>
  <dd><span class="sig">S8StackBuilder(S8BuildContext context, BuildPolicy policy, String... requiredTargetNames)</span></dd>
  <dt>build()</dt>
  <dd>Run the queue. <span class="sig">void build() throws IOException, S8CmdException, S8BuildException</span></dd>
</dl>
<h2 id="policy">BuildPolicy</h2>
<ul>
  <li><code>FORCE</code> — always build the required targets; build a dependency when its published build is not up to date. This is the default of <code>s8-tools compile</code>.</li>
  <li><code>LAZY</code> — skip the freshness check and only build a module that has never been built. This is <code>s8-tools compile -l</code>.</li>
</ul>
<p>A module that is not buildable yet, because a dependency is still waiting, goes back to the end of the queue.</p>
<h2 id="example">Example</h2>
@@code@@
<p>A module with a <code>main</code> class also gets <code>{stack.root}/{target}/_exec.sh</code>, which ends with:</p>
<pre><code>"$JAVA_HOME/bin/java" --module-path "$MODULE_PATH" --module "$MAIN_MODULE/$MAIN_CLASS" "$@"</code></pre>
""",
        code=codebox(
            "BuildAll.java",
            "java",
            """
S8BuildContext context = new S8BuildContext();
new S8StackBuilder(context, BuildPolicy.FORCE, "S8/S8-pkgs-ui-aloe").build();
""",
        ),
    ),
)
