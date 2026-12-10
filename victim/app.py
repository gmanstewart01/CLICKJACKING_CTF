import os, time, hmac
from flask import Flask, request, jsonify, render_template_string, abort

app = Flask(__name__)
FLAG = os.environ["FLAG"]
TOKEN = os.environ["ADMIN_TOKEN"]
PUBLISH_TTL = 60          # flag is exposed for 60s after admin publishes
published_at = 0

def is_admin():
    return hmac.compare_digest(request.cookies.get("admin", ""), TOKEN)

# NOTE: intentionally NO X-Frame-Options / CSP frame-ancestors header. (the bug)

PAGE = """
<!doctype html><title>VaultNotes - Settings</title>
<style>
 body{font-family:sans-serif;background:#f4f4f8;margin:0}
 .card{margin:40px;padding:24px;background:#fff;border-radius:8px;width:420px}
 button{padding:12px 20px;font-size:16px;background:#c0392b;color:#fff;border:0;border-radius:6px;cursor:pointer}
 #msg{margin-top:12px;color:#555}
</style>
<div class="card">
  <h2>VaultNotes Admin Settings</h2>
  <p>Publishing makes the secret notes page public for 60 seconds.</p>
  <button id="pub">Publish secret notes</button>
  <div id="msg"></div>
</div>
<script>
document.getElementById('pub').addEventListener('click', async () => {
  const r = await fetch('/api/publish', {method:'POST', credentials:'same-origin'});
  document.getElementById('msg').textContent = r.ok ? 'Published!' : 'Admins only.';
});
</script>
"""

@app.get("/")
def index():
    return '<h1>VaultNotes</h1><p>Our notes are private. Admins manage them under <a href="/settings">/settings</a>.</p>'

@app.get("/settings")
def settings():
    return render_template_string(PAGE)

@app.post("/api/publish")
def publish():
    global published_at
    if not is_admin():
        abort(403)
    published_at = time.time()
    return jsonify(ok=True)

@app.get("/flag")
def flag():
    if time.time() - published_at < PUBLISH_TTL:
        return FLAG
    abort(404)

app.run(host="0.0.0.0", port=8080)
