for i in range(1, 101):
    print("Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or str(i))

# print(*map(lambda i: 'Fizz' * (not i % 3) + 'Buzz' * (not i % 5) or i, range(1, 101)), sep="\n")
