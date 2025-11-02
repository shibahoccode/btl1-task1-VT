import socket
import threading

HOSTS = {
    "app.local": {
        "backends": ["backend1:9001", "backend2:9001", "app:9001"],
        "policy": "round-robin",
        "index": 0
    },
       "localhost:8080": {  
        "backends": ["app:9001"],
        "policy": "round-robin",
        "index": 0
    }
}

def select_backend(host):
    cfg = HOSTS.get(host)
    if not cfg:
        return None
    backends = cfg["backends"]
    if cfg["policy"] == "round-robin":
        ## TODO
        backend = backends[cfg["index"] % len(backends)]
        cfg["index"] = (cfg["index"] + 1) % len(backends)
        return backend
    else:
        return backends[0]

def handle_client(client_socket):
    raw = client_socket.recv(4096)
    if not raw:
        client_socket.close()
        return

    lines = raw.split("\r\n")
    if len(lines[0].split()) < 3:
        client_socket.close()
        return

    headers = {}
    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip()] = v.strip()

    ## TODO hostname, port 
    backend = select_backend(headers["Host"])
    hostname, port = backend.split(":")
    
    remote = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    remote.connect((hostname, int(port)))
    remote.send(raw)

    while True:
        data = remote.recv(4096)
        if not data:
            break
        client_socket.send(data)

    remote.close()
    client_socket.close()

def start_proxy(listen_ip="0.0.0.0", listen_port=8080):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((listen_ip, listen_port))
    server.listen(5)
    print("[Proxy] Listening on {}:{}".format(listen_ip, listen_port))

    while True:
        client_socket, addr = server.accept()
        t = threading.Thread(target=handle_client, args=(client_socket,))
        t.start()

if __name__ == "__main__":
    start_proxy()
