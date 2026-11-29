from src.lab04.io_txt_csv import write_csv
import timeit
from collections import deque
from pathlib import Path

from src.lab10.linked_list import ll_prepend


def bench_queue(n):
    def list_operation():
        lst = list(range(n))
        for _ in range(n):
            lst.pop(0)

    def deque_operation():
        dq = deque(range(n))
        for _ in range(n):
            dq.popleft()

    t_list = timeit.timeit(list_operation, number=1)
    t_deque = timeit.timeit(deque_operation, number=1)

    return t_list, t_deque


def bench_prepend(n):
    def list_operation():
        lst = []
        for i in range(n):
            lst.insert(0, i)

    def linked_list_operation():
        head = None
        for i in range(n):
            head = ll_prepend(head, i)

    t_list = timeit.timeit(list_operation, number=1)
    t_linked = timeit.timeit(linked_list_operation, number=1)

    return t_list, t_linked


def run_benchmarks():
    results = []

    print(f"{'Операция':<25} {'n':<10} {'list':<15} {'deque/ll':<15} {'разница':<12}")

    for n in (10_000, 100_000):
        t_list, t_deque = bench_queue(n)
        ratio = t_list / t_deque if t_deque else 0

        print(f"{'queue':<25} {n:<10} {t_list:<15.6f} {t_deque:<15.6f} {ratio:.2f}x")
        results.append(["queue", n, t_list, t_deque, ratio])

        t_list, t_linked = bench_prepend(n)
        ratio = t_list / t_linked if t_linked else 0

        print(f"{'prepend':<25} {n:<10} {t_list:<15.6f} {t_linked:<15.6f} {ratio:.2f}x")
        results.append(["prepend", n, t_list, t_linked, ratio])

    
    output = Path("data/lab10/bench.csv")

    write_csv(results, output, header=("operation", "n", "list_seconds", "deque_or_linked_seconds", "ratio"))

if __name__ == "__main__":
    run_benchmarks()
