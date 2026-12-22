import json
import sys
import random

from unique import Unique
from print_result import print_result
from cm_timer import cm_timer_1

path = sys.argv[1] if len(sys.argv) > 1 else 'data_light.json'

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    return sorted(Unique(item['job-name'] for item in arg if len(item['job-name']) > 10))


@print_result
def f2(arg):
    return [x for x in arg if x.lower().startswith('разработчик')]


@print_result
def f3(arg):
    return [x + ' со знанием английского' for x in arg]


@print_result
def f4(arg):
    return list(zip(arg, (round(random.gauss(150000, 20000)) for _ in arg)))


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))