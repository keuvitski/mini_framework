from add_route import route

@route("/", methods=['GET','POST'])
def index(request):
    return "Hello!"

@route("/hello")
def hello(request):
    return "Hi!"

@route("/get/users")
def hello(request):
    return "GET USERS"

@route("/goodbye")
def goodbye(request):
    return "Bye!"
