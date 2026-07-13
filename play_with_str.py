def func1():
    b = "Prabal"

    def func2():
        nonlocal b
        print(b)

    return func2()


b = func1()
