from add_route import route_dict

def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    method = environ.get("REQUEST_METHOD", "GET").upper()
    if method == 'POST':
        try:
            req_body = environ.get('wsgi.input', None)
            if req_body is None:
                start_response("400 Bad Request", [("Content-Type", "text/plain")])
                return [b"400 Bad Request"]
        except SyntaxError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"400 Bad Request"]

    handler = route_dict.get(path)
    if handler and method in handler[1]:
        body = handler[0](environ)
        if isinstance(body, str):
            body = body.encode()
        start_response("200 OK", [("Content-Type", "text/plain")])
        return [body]
    else:
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Not Found"]
