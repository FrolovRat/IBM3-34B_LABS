from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.begin = perf_counter()

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = perf_counter() - self.begin
        print('time: {:.4f}'.format(elapsed))
        return False


@contextmanager
def cm_timer_2():
    begin = perf_counter()
    try:
        yield
    finally:
        elapsed = perf_counter() - begin
        print('time: {:.4f}'.format(elapsed))


if __name__ == '__main__':
    print('Таймер на основе класса:')
    with cm_timer_1():
        sleep(5.5)
    print('Таймер через contextlib:')
    with cm_timer_2():
        sleep(5.5)
