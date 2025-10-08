# Backend implementation

## Cấu trúc dự án

```
BTL1-HK251/
├─ daemon/
│  ├─ __init__.py
│  ├─ weaprous.py         # Lớp WeApRous: quản lý routes và chạy server
│  ├─ backend.py          # Backend: chạy socket server nhận request, kết nối với router
│  ├─ httpadapter.py      # Adapter: parse request, gọi handler, trả response
│  ├─ request.py          # Request class: parse HTTP request headers/method/path/body
│  ├─ response.py         # Response class: build HTTP response (header + body)
├─ www/
│  ├─ index.html          # Trang chính
│  ├─ login.html          # Trang đăng nhập
│  ├─ chat.html           # Trang chat yêu cầu cookie
├─ static/
│  ├─ css/
│  │  └─ styles.css
│  ├─ images/
│     └─ welcome.png
├─ start_sampleapp.py     # Entry point: khởi tạo WeApRous và routes
├─ Dockerfile
└─ docker-compose.yml
```

## WeApRous

```py
from backend import create_backend

class WeApRous:
    def __init__(self):
        self.routes = {}

    def route(self, path, methods=["GET"]):
        def decorator(func):
            ## TODO
        return decorator

    def prepare_address(self, ip, port):
        self.ip = ip
        self.port = port

    def run(self):
        create_backend(self.ip, self.port, self.routes)
```

- `__init__`: tạo `self.routes` để lưu URL → handler.

- `@route(path)`: decorator đăng ký hàm xử lý cho URL.

- `prepare_address(ip, port)`: thiết lập địa chỉ server.

- `run()`: gọi `create_backend(ip, port, routes)` để chạy server, nhận request, gọi handler, trả response.

## API and Cookie

- **GET /css/styles.css**  
  Trả về file CSS để style các trang HTML.

- **GET /images/welcome.png**  
  Trả về file ảnh `welcome.png`.

- **GET /**  
  Trả về trang chính `index.html`. Không yêu cầu đăng nhập hay cookie.

- **GET /login**  
  Trả về trang đăng nhập `login.html`.

- **POST /login_post**  
  Xử lý form đăng nhập.  
  - Body: `username=<username>&password=<password>`  
  - Nếu đúng (`admin` / `123`), trả về **Login successful!** và set cookie `session_id`.  
  - Nếu sai, trả về **Login failed!** với code `401`.

- **GET /chat**  
  Trả về trang `chat.html`.  
  - Yêu cầu cookie `session_id` hợp lệ.  
  - Nếu không có hoặc không hợp lệ, trả về **Unauthorized! Please login first** với code `401`.

## **Truy cập ứng dụng**:

- Trang chủ: [http://localhost:9001/](http://localhost:9001/)
- Trang đăng nhập: [http://localhost:9001/login](http://localhost:9001/login)
- Trang chat: [http://localhost:9001/chat](http://localhost:9001/chat) (yêu cầu cookie session hợp lệ)