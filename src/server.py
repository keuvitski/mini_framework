import socket
from app import app
import main

def wsgi_server(app):
    server = socket.socket()
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("", 8000))
    server.listen(5)
    print("Server running on http://localhost:8000")

    while True:
        conn, addr = server.accept()
        request_bytes = conn.recv(4096)
        if not request_bytes:
            conn.close()
            continue

        try:
            headers_bytes, _, body_bytes = request_bytes.partition(b"\r\n\r\n")
            headers_text = headers_bytes.decode(errors="ignore")
            first_line = headers_text.split("\r\n")[0]
            method, path, _ = first_line.split(" ")
            body_request = body_bytes.decode("utf-8", errors="ignore").strip()
        except ValueError:
            conn.close()
            continue

        environ = {
            "REQUEST_METHOD": method,
            "PATH_INFO": path,
            "wsgi.input": body_request
        }

        headers_sent = []

        def start_response(status, headers):
            headers_sent.append((status, headers))

        body = b"".join(app(environ, start_response))

        if headers_sent:
            status, headers = headers_sent[0]
        else:
            status, headers = "500 Internal Server Error", [("Content-Type", "text/plain")]


        response = f"HTTP/1.1 {status}\r\n"
        for h, v in headers:
            response += f"{h}: {v}\r\n"
        response += "\r\n"

        conn.send(response.encode() + body)
        conn.close()

if __name__ == "__main__":
    wsgi_server(app)
