def print_result(function):
    def decorated(*args, **kwargs):
        value = function(*args, **kwargs)
        print(function.__name__)
        if isinstance(value, dict):
            for key in value:
                print(key, '=', value[key])
        elif isinstance(value, list):
            for element in value:
                print(element)
        else:
            print(value)
        return value
    return decorated


@print_result
def test_1():
    return 1


@print_result
def test_2():
    return 'iu5'


@print_result
def test_3():
    return {'a': 1, 'b': 2}


@print_result
def test_4():
    return [1, 2]


if __name__ == '__main__':
    print('!!!!!!!!')
    test_1()
    test_2()
    test_3()
    test_4()
