import random

def gen_random(num_count, begin, end, step=1):
    for _ in range(num_count):
        val = round(random.gauss(begin, end))
        yield max(begin, min(end, val))

print(list(gen_random(5, 1, 3)))