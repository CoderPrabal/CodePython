def lowercase_decorator(function):
    def wrapper():
        func = function()
        return func.lower()

    return wrapper


@lowercase_decorator
def hello():
    return 'Hello world'


print(hello())
