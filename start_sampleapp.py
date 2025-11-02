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
    return serve_file("/images/welcome.png")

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
    ## TODO login.html
    path = os.path.join(WWW_DIR, "login.html")
    try:
        with open(path, "r") as f:
            content=f.read()
        return Response(content, code=200, content_type="text/html")
    except IOError:
        return Response("File not found", code=404, content_type="text/plain")
    


@app.route("/login_post", methods=["POST"])
def login_post(req):
    body = req.body.decode("utf-8")
    params = urlparse.parse_qs(body)
    username = params.get("username", [""])[0]
    password = params.get("password", [""])[0]
    ## TODOD check username and password -> create SESSIONS
    if username == "admin" and password == "123":
     session_id = "sess123"
     SESSIONS[session_id] = username
     res=Response("Login successfull", code=200)
     res.headers["Set-Cookie"] = "session_id={}; HttpOnly; Path=/".format(session_id)
     return res
    else:
        return Response("Login failed!",code=401)


@app.route("/chat")
def chat(req):
    ## TODOD check SESSIONS 
    cookie_header=req.headers.get("cookie", "")
    session_id=None
    if "session_id=" in cookie_header:
        session_id = cookie_header.split("session_id=")[-1].split(";")[0].strip()

    if session_id not in SESSIONS:
        return Response("Unauthorized! Please login first", code=401)
    path = os.path.join(WWW_DIR, "chat.html")
    with open(path, "r") as f:
        content = f.read()
    return Response(content, code=200, content_type="text/html")

if __name__ == "__main__":
    app.prepare_address("0.0.0.0", 9001)
    app.run()