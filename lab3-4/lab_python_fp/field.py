def field(items, *args):
    assert len(args) > 0
    if len(args) == 1:
        for item in items:
            if item.get(args[0]) is not None:
                yield item[args[0]]
    else:
        for item in items:
            selected = {}
            for key in args:
                if item.get(key) is not None:
                    selected[key] = item[key]
            if len(selected) > 0:
                yield selected


transport = [
    {'title': 'Колесо', 'wheels': 1, 'capacity': None},
    {'title': 'Садовая тележка', 'wheels': 2, 'capacity': 150},
    {'title': 'Тачка строительная', 'wheels': 1, 'capacity': 100},
    {'title': 'Грузовик', 'wheels': 6, 'capacity': 5000},
    {'title': None, 'wheels': 4, 'capacity': 3500},
    {'title': None, 'wheels': None, 'capacity': None},
]

if __name__ == '__main__':
    print('Ключ title:', list(field(transport, 'title')))
    print('Ключ capacity:', list(field(transport, 'capacity')))
    print('Ключи title и capacity:')
    for row in field(transport, 'title', 'capacity'):
        print(row)
