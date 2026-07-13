from functools import reduce

nums = [3, 2, 6, 8, 4]

num_even = filter(lambda n: n % 2 == 0, nums)

double_even = map(lambda n: n * 2, num_even)

product = reduce(lambda a, b: a * b, nums)

print(product)
