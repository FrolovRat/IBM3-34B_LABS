from random import uniform


def gen_random(num_count, begin, end):
    numbers = sorted(uniform(begin, end) for i in range(num_count))
    for number in numbers:
        yield number


if __name__ == '__main__':
    print('gen_random(5, 1, 3):', [round(x, 2) for x in gen_random(5, 1, 3)])
    print('gen_random(8, 0, 100):', [round(x, 2) for x in gen_random(8, 0, 100)])
    print('gen_random(6, -10, 10):', [round(x, 2) for x in gen_random(6, -10, 10)])
