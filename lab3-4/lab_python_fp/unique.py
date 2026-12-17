from gen_random import gen_random


class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.keys = set()

    def __next__(self):
        for item in self.items:
            key = item
            if isinstance(item, (int, float)):
                key = item % 10
            elif self.ignore_case and isinstance(item, str):
                key = item.lower()
            if key not in self.keys:
                self.keys.add(key)
                return item
        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(data, '->', list(Unique(data)))

    data = [3, 13, 23, 5, 15, 7, 27, 30]
    print(data, '->', list(Unique(data)))

    data = [-1, 9, 19, 4, -6, 14]
    print(data, '->', list(Unique(data)))

    data = (x * 5 for x in range(1, 9))
    print('(x * 5 for x in range(1, 9)) ->', list(Unique(data)))

    data = gen_random(10, 1, 3)
    print('gen_random(10, 1, 3) ->', [round(x, 3) for x in Unique(data)])

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(data, '->', list(Unique(data)))
    print(data, 'ignore_case=True ->', list(Unique(data, ignore_case=True)))
