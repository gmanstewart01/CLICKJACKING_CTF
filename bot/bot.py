import os, re, threading
from flask import Flask, request
from playwright.sync_api import sync_playwright

app = Flask(__name__)
TOKEN = os.environ["ADMIN_TOKEN"]
BASE = "http://attacker.lab.test"
lock = threading.Lock()

FORM = """<h2>Admin bot</h2>
<p>Submit the path of your page on the attacker server (e.g. <code>/exploit.html</code>).
The admin will open it in a 1000x700 window and click once at (500, 350).</p>
<form method=post action=/visit><input name=path value=/exploit.html size=40>
<button>Send to admin</button></form>"""

@app.get("/")
def index():
    return FORM

@app.post("/visit")
def visit():
    path = request.form.get("path", "")
    if not re.fullmatch(r"/[A-Za-z0-9_./-]{0,100}", path) or ".." in path:
        return "Invalid path", 400
    with lock, sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1000, "height": 700})
        ctx.add_cookies([{"name": "admin", "value": TOKEN,
                          "url": "http://victim.lab.test:8080",
                          "httpOnly": True, "sameSite": "Lax"}])
        page = ctx.new_page()
        page.goto(BASE + path, timeout=10000)
        page.wait_for_timeout(1500)
        page.mouse.click(500, 350)
        page.wait_for_timeout(1500)
        browser.close()
    return "Admin visited your page and clicked. Check the target for changes."

app.run(host="0.0.0.0", port=8081)
