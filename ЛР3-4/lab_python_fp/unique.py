class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.seen = set()
        self.ignore_case = kwargs.get('ignore_case', False)

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            item = next(self.items)
            if isinstance(item, (int, float)):
                key = abs(item)
            else:
                key = item
            if key not in self.seen:
                self.seen.add(key)
                return item


data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
print(list(Unique(data)))

data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
print(list(Unique(data)))
print(list(Unique(data, ignore_case=True)))