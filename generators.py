def low_case(func):
    def inner(a):
        return a.lower()

    return inner


@low_case
def get_the_string(a):
    return a


print(get_the_string("Pratfall"))
