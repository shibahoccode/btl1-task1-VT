from daemon.weaprous import WeApRous
from daemon import Response
import os
import mimetypes
import urlparse

app = WeApRous()

WWW_DIR = os.path.join(os.path.dirname(__file__), "www")
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
SESSIONS = {}

def serve_file(path):
    file_path = os.path.join(STATIC_DIR, *path.strip("/").split("/"))
    if not os.path.isfile(file_path):
        return Response("File not found", code=404, content_type="text/plain")
    content_type, _ = mimetypes.guess_type(file_path)
    if content_type is None:
        content_type = "application/octet-stream"

    with open(file_path, "rb") as f:
        content = f.read()

    return Response(content, code=200, content_type=content_type)

@app.route("/css/styles.css")
def css(req):
    return serve_file("/css/styles.css")

@app.route("/images/welcome.png")
def img(req):
    ## TODO images

@app.route("/")
def index(req):
    path = os.path.join(WWW_DIR, "index.html")
    try:
        with open(path, "r") as f:
            content = f.read()
        return Response(content, code=200, content_type="text/html")
    except IOError:
        return Response("File not found", code=404, content_type="text/plain")

@app.route("/login")
def login(req):
    t## TODO login.html


@app.route("/login_post", methods=["POST"])
def login_post(req):
    body = req.body.decode("utf-8")
    params = urlparse.parse_qs(body)
    username = params.get("username", [""])[0]
    password = params.get("password", [""])[0]
    ## TODOD check username and password -> create SESSIONS


@app.route("/chat")
def chat(req):
    ## TODOD check SESSIONS
    if session_id not in SESSIONS:
        return Response("Unauthorized! Please login first", code=401)
    path = os.path.join(WWW_DIR, "chat.html")
    with open(path, "r") as f:
        content = f.read()
    return Response(content, code=200, content_type="text/html")

if __name__ == "__main__":
    app.prepare_address("0.0.0.0", 9001)
    app.run()