route_dict = {}

def route(path, methods='GET'):
    def wrapper(func):
        route_dict[path] = [func, methods]
        return func
    return wrapper
