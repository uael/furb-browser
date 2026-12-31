"""The laws of the kit browser on a real Chrome, each with its planted fault. The kit mcp stands beside it. In the folder of furb: PYTHONPATH=check python ../furb-browser/check.py"""
import asyncio, atexit, concurrent.futures, http.server, json, os, pathlib, re, shutil, subprocess, sys, tempfile, threading, time, types
from kit import prove
here = pathlib.Path(__file__).parent
mcp = next(one for one in (here.parent / "furb-mcp", here.parent / "mcp") if one.exists())
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" if sys.platform == "darwin" else shutil.which("google-chrome")
FORM = b"""<title>Shop</title><h1>Order</h1><form onsubmit="document.body.innerHTML = '<p>Thanks ' + who.value + ', ' + size.value; return false">
<label>Name <input id=who></label><label>Size <select id=size><option>Small<option>Large</select></label><button>Send</button></form>"""

class Shop(http.server.BaseHTTPRequestHandler):
  def log_message(self, *_): pass
  def do_GET(self):
    if self.path == "/its": time.sleep(11)  # as a browser that has just begun on a full machine, which stood still for longer
    self.send_response(200)
    self.send_header("Content-Type", "text/html")
    self.end_headers()
    self.wfile.write(FORM)

def begins(w, flag="--chromeArg=--no-sandbox"):
  """A home of this play alone, for each browser that begins in it."""
  w.most = 60  # so many seconds a command has, since npx and a browser begin inside one
  atexit.register(subprocess.run, ["pkill", "-f", str(w.folder)])
  (npx := w.folder / "bin/npx").parent.mkdir()
  npx.write_text(f"#!/bin/sh\ncase \"$*\" in *--isolated*) set -- \"$@\" {flag};; esac\nPATH='{os.environ['PATH']}' exec npx \"$@\"\n")  # macOS lets no sandbox begin another one, and this runs behind the door of furb
  npx.chmod(0o755)
  w.env |= {"HOME": tempfile.mkdtemp(dir=w.folder), "npm_config_cache": os.path.expanduser("~/.npm"), "PATH": f"{npx.parent}:{os.environ['PATH']}"}
  return pathlib.Path(w.env["HOME"])

def opens(w):
  """A page of the shop, in a browser of this play alone. uid(words) finds a thing on it."""
  begins(w)
  return w.go(f"p = await browser('localhost:{shop.server_port}')\nuid = lambda words, page: re.search(r'uid=(\\S+) ' + words, page)[1]\npage = await p.read()\np")

def fills(w):
  """An agent fills a form, sends it and reads what comes"""
  got = opens(w)
  assert "button \"Send\"" in got and "Page " in got, got
  got = w.go("page = await p.fill(uid('textbox', page), 'Ada')\npage = await p.fill(uid('combobox', page), 'Large')\nawait p.click(uid('button', page), span())")
  assert "Thanks Ada, Large" in got, got

def runs(w):
  """A function of JavaScript gives its value"""
  opens(w)
  got = w.go("print(len(await p.run('() => [document.title, 2]')))")
  assert "\n2" in got, got

def looks(w):
  """An agent sees the page as a person does, and as a phone shows it by the words that it reads of do()"""
  opens(w)
  got = w.go("await p.look()")
  assert "[image " in got and "1280x900" in got, got
  got = w.go("await eval(re.search(r'p\\.do\\(\"emulate\".*?\\)', type(p).do.__doc__)[0])\nprint('wide', await p.run('() => screen.width'), 'touch', await p.run('() => navigator.maxTouchPoints > 0'))")
  assert "wide 390 touch True" in got, got

def gone(w):
  """A page of a browser that ended is told as gone, and its number reaches no page of the next one"""
  opens(w)
  subprocess.run(["pkill", "-f", str(w.folder)])
  while not subprocess.run(["pgrep", "-f", str(w.folder)], stdout=subprocess.DEVNULL).returncode: time.sleep(0.1)
  got = w.go("q = await browser('localhost:%d')\nq.id == p.id\nawait p.read()" % shop.server_port)
  assert "True" in got and "that page is gone" in got, got

def lacks(w):
  """With no kit mcp the person is asked for it, and where he cannot be a step says which one it is"""
  got = w.go("async def no(name): raise Refused('not here')\nkits['browser']['kit'] = no\ndel kits['mcp']\nawait browser()")
  assert "await install('uael/furb-mcp')" in got, got
  got = w.go("async def asks(what): print('He is asked' + ' for', what)\nkits['store'] = {'install': asks}\nawait browser()")
  assert "He is asked for uael/furb-mcp" in got, got
  got = w.go("async def comes(name): print('It is' + ' turned on:', name)\nkits['browser']['kit'] = comes\nawait browser()")
  assert "It is turned on: mcp" in got and "He is asked" not in got, got

def crashes(w):
  """A Chrome that ends as it begins is told as that, and not as a page that nobody used. Behind the door of furb it does so with no flag"""
  begins(w, "")
  got = w.go(f"await browser('localhost:{shop.server_port}')")
  assert "Chrome does not start here" in got, got

def his(w):
  """In the Chrome of the person an agent reads the tab that he has open. What it opens there has half a minute to come, and leaves that tab alone"""
  at = begins(w) / ("Library/Application Support/Google/Chrome" if sys.platform == "darwin" else ".config/google-chrome")  # where each program looks for his
  with subprocess.Popen([CHROME, "--headless=new", "--no-sandbox", "--no-first-run", "--no-default-browser-check", "--use-mock-keychain", "--password-store=basic", f"--user-data-dir={at}", "--remote-debugging-port=0", f"http://localhost:{shop.server_port}/his"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as run:
    while not (at / "DevToolsActivePort").exists(): time.sleep(0.1)
    got = w.go(f"q = await browser('localhost:{shop.server_port}/its', his=True)\nawait q.close()\nlisted = await browser(his=True)\np = await browser(re.search(r'(?m)^(\\d+): .*/his', listed)[1], his=True)\nawait p.read()")
    run.kill()
  assert "button \"Send\"" in got and "/his" in got and "/its" not in got.split("listed =")[-1], got

def tools(args):
  """The words that each tool of the server takes. No browser begins for that."""
  with subprocess.Popen(["npx", *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, cwd=os.path.expanduser("~")) as run:
    def put(**what): run.stdin.write(json.dumps({"jsonrpc": "2.0", **what}) + "\n"); run.stdin.flush()
    put(id=1, method="initialize", params={"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "furb", "version": "1"}})
    run.stdout.readline()
    put(method="notifications/initialized")
    put(id=2, method="tools/list")
    got = next(one for one in map(json.loads, run.stdout) if one.get("id") == 2)
    run.kill()
  return {one["name"]: {*one["inputSchema"].get("properties", {})} for one in got["result"]["tools"]}

def knows(w):
  """The server knows each word that a verb gives it, in a browser of an agent and in that of the person"""
  said, known = [], {}
  def call(_, line, given, *more, **how):
    one, got = json.loads(given), asyncio.get_running_loop().create_future()
    said.append((tuple(one["servers"]["browser"]["args"]), line.split()[-1], {*one["given"]}))
    got.set_result("1: a (http://a) [selected]\n[image/png: /tmp/a.png]")
    return got
  async def view_image(path): pass
  own = {"re": re, "asyncio": asyncio, "span": lambda *_: None, "say": print, "shorten": str, "Refused": RuntimeError, "me": types.SimpleNamespace(name="a", cwd="."), "kits": {"images": {"view_image": view_image}, "mcp": {"folder": "/kits/mcp"}}, "call": call, "folder": "/kits/browser"}
  exec((w.kits["browser"] / "agent.py").read_text(), own)
  async def each():
    for his in False, True:
      await own["browser"](his=his)
      p = await own["browser"]("a.b", his)
      for one in p.read(), p.click("1"), p.fill("1", "a"), p.press("Enter"), p.wait("a"), p.go(), p.go("a.b"), p.run("() => 1", "1"), p.look("1"), p.look(full=True), p.console(), p.close(): await one
  with concurrent.futures.ThreadPoolExecutor(1) as side: side.submit(asyncio.run, each()).result()  # the kit under play has a loop in this thread
  for args, tool, words in said:
    if args not in known: known[args] = tools(args)
    assert words <= known[args].get(tool, set()), (tool, words - known[args].get(tool, set()))

subprocess.run(["npx", "-y", "chrome-devtools-mcp@1.17.0", "--version"], check=True, stdout=subprocess.DEVNULL)
shop = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Shop)
threading.Thread(target=shop.serve_forever, daemon=True).start()
prove(f"{here} {mcp} kits/images", {
  knows: ('"isolatedContext": me.name', '"isolated": me.name'),
  fills: ("uid=uid, includeSnapshot=True", "uid=uid"),
  runs: ("json.loads(value[1]) if value else", ""),
  looks: [('await kits["images"]["view_image"](path[1])', "pass"), ('viewport="390x844x3,mobile,touch"', 'viewport="500x844x1"')],
  gone: ('"process": p.process}', '"process": None}'),
  lacks: [('if "mcp" not in kits: raise', "if None: raise"), ('await kits["store"]["install"]("uael/furb-mcp")', "pass"), ('try: await kit("mcp")', "try: raise Refused()")],
  crashes: ('if tool == "new_page"', "if None"),
  his: [('["--autoConnect", "--backgroundNewPages"] if p.his', '["--autoConnect", "--backgroundNewPages"] if None'), ('"timeout": _OPENS, ', "")],
})
