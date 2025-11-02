# -*- coding: utf-8 -*-
import socket
from httpadapter import handle_http
from response import Response

def run_backend(ip, port, router):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((ip, port))
    s.listen(5)
    print("[Backend] Running at %s:%d" % (ip, port))

    while True:
        conn, addr = s.accept()
        print("[Backend] Connection from", addr)
        def handler(req):
            ## TODO
            if req.path in router:
                func, methods = router[req.path]
                # Kiểm tra method có hợp lệ không
                if req.method in methods:
                    return func(req)
                else:
                    # Method không được phép
                    return Response("Method Not Allowed", code=405)
            else:
                # Route không tồn tại
                return Response("Not Found", code=404)
        handle_http(conn, handler)


def create_backend(ip, port, router):
    run_backend(ip, port, router)
