# ЛР7 — Поиск, сортировка и измерение времени

## `search.py`

```python
def linear_search(nums, x):
    """Возвращает индекс первого вхождения x или -1, если элемента нет."""
    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1


def binary_search(sorted_nums, x):
    """
    Выполняет бинарный поиск элемента x.

    Возвращает индекс любого вхождения x или -1, если элемента нет.
    На неотсортированном списке результат не определён.
    """
    lo = 0
    hi = len(sorted_nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if sorted_nums[mid] == x:
            return mid
        elif sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


def two_sum_brute(nums, target):
    """Находит пару индексов i < j, сумма элементов которых равна target."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)

    return None


def two_sum_fast(nums, target):
    """Находит пару индексов i < j за один проход с помощью словаря."""
    seen = {}

    for i in range(len(nums)):
        needed = target - nums[i]

        if needed in seen:
            return (seen[needed], i)

        seen[nums[i]] = i

    return None
```
в файле search.py реализованы алгоритмы поиска элементов в списках, а также два способа решения задачи two sum.
### linear_search
выполняет линейный поиск элемента. программа последовательно проверяет каждый элемент списка и сравнивает его с искомым значением. если элемент найден, функция возвращает индекс его первого вхождения. если такого элемента нет, возвращается -1. данный алгоритм подходит для любых списков, даже если они не отсортированы.

### binary_search
выполняет бинарный (двоичный) поиск элемента. для работы алгоритма список обязательно должен быть отсортирован. на каждом шаге программа проверяет средний элемент и определяет, в какой половине списка может находиться искомое значение. затем ненужная половина отбрасывается. процесс повторяется, пока элемент не будет найден или пока не закончится область поиска. функция возвращает индекс найденного элемента или -1, если элемент отсутствует.

### two_sum_brute
решает задачу two sum простым перебором. функция ищет два элемента списка, сумма которых равна заданному числу. для этого она проверяет все возможные пары элементов, причём индексы элементов не должны совпадать. если подходящая пара найдена, функция возвращает два её индекса в виде кортежа. если такой пары нет, возвращается None.

### two_sum_fast
решает ту же задачу two sum, но использует более быстрый способ поиска с помощью словаря. программа проходит по списку один раз и для каждого элемента проверяет, встречалось ли ранее число, которое вместе с ним даёт нужную сумму. если такая пара найдена, возвращаются её индексы. этот способ позволяет не перебирать все возможные пары элементов.


## `sorting.py`

```python
def bubble_sort(nums):
    """Сортирует список пузырьковым методом и возвращает новый список."""
    result = nums.copy()
    n = len(result)

    for i in range(n):
        swapped = False

        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def insertion_sort(nums):
    """Сортирует список методом вставок и возвращает новый список."""
    result = nums.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result


def selection_sort(nums):
    """Сортирует список методом выбора и возвращает новый список."""
    result = nums.copy()
    n = len(result)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j

        result[i], result[min_index] = result[min_index], result[i]

    return result

```

в файле sorting.py реализованы три алгоритма сортировки списков: пузырьковая сортировка, сортировка вставками и сортировка выбором.
все функции создают копию исходного списка и выполняют сортировку уже этой копии. благодаря этому первоначальный список не изменяется.

### bubble_sort 
пузырьковая сортировка. программа сравнивает соседние элементы и меняет их местами, если они стоят в неправильном порядке. после каждого прохода наибольший из оставшихся элементов перемещается в конец списка. процесс повторяется до полной сортировки. также используется дополнительная проверка swapped, которая показывает, были ли перестановки за текущий проход. если список уже отсортирован, алгоритм может завершить работу раньше.

### insertion_sort 
сортировка вставками. программа постепенно разделяет список на отсортированную и неотсортированную части. каждый следующий элемент берётся из неотсортированной части и вставляется на подходящее место в отсортированной части. для этого более крупные элементы сдвигаются вправо. процесс продолжается, пока все элементы не окажутся на своих местах.

### selection_sort 
сортировка выбором. на каждом шаге программа находит наименьший элемент в неотсортированной части списка и меняет его местами с первым элементом этой части. после этого граница отсортированной части сдвигается на одну позицию вправо. алгоритм повторяется, пока весь список не будет отсортирован.


## `check.py`

```python
import random

from .search import linear_search, binary_search
from .search import two_sum_brute, two_sum_fast
from .sorting import bubble_sort, insertion_sort, selection_sort


def check_sorting(fn, trials=100):
    """Проверяет сортировку на случайных списках."""
    checks = 0

    for _ in range(trials):
        nums = [random.randint(-100, 100) for _ in range(random.randint(0, 50))]

        original = nums.copy()

        assert fn(nums) == sorted(nums)
        checks += 1

        assert nums == original
        checks += 1

    return checks


def check_search():
    """Проверяет линейный и бинарный поиск."""
    checks = 0

    for _ in range(100):
        nums = [random.randint(-100, 100) for _ in range(random.randint(0, 50))]

        x = random.randint(-100, 100)

        try:
            expected = nums.index(x)
        except ValueError:
            expected = -1

        assert linear_search(nums, x) == expected
        checks += 1

        sorted_nums = sorted(nums)

        if sorted_nums:
            queries = [x, sorted_nums[0], sorted_nums[-1], sorted_nums[-1] + 1]
        else:
            queries = [x, 0]

        for value in queries:
            result = binary_search(sorted_nums, value)

            if value in sorted_nums:
                assert 0 <= result < len(sorted_nums)
                checks += 1

                assert sorted_nums[result] == value
                checks += 1
            else:
                assert result == -1
                checks += 1

    return checks


def check_two_sum(trials=100):
    """Проверяет оба способа решения задачи Two Sum."""
    checks = 0

    for _ in range(trials):
        nums = [random.randint(-100, 100) for _ in range(random.randint(0, 50))]

        if len(nums) >= 2 and random.random() < 0.5:
            i, j = random.sample(range(len(nums)), 2)
            target = nums[i] + nums[j]
        else:
            target = random.randint(-200, 200)

        brute_result = two_sum_brute(nums, target)
        fast_result = two_sum_fast(nums, target)

        assert (brute_result is None) == (fast_result is None)
        checks += 1

        if brute_result is not None:
            i, j = brute_result
            assert 0 <= i < j < len(nums)
            checks += 1

            assert nums[i] + nums[j] == target
            checks += 1

        if fast_result is not None:
            i, j = fast_result
            assert 0 <= i < j < len(nums)
            checks += 1

            assert nums[i] + nums[j] == target
            checks += 1

    return checks


def main():
    checks = 0

    checks += check_sorting(bubble_sort)
    checks += check_sorting(insertion_sort)
    checks += check_sorting(selection_sort)

    checks += check_search()
    checks += check_two_sum()

    print(f"OK: {checks} проверок")


if __name__ == "__main__":
    main()
```
в файле check.py реализованы автоматические проверки правильности работы алгоритмов поиска, сортировки и решения задачи two sum. для создания случайных списков используется модуль random, а нужные функции импортируются из файлов search.py и sorting.py.

### check_sorting(fn, trials=100)
проверяет работу переданной функции сортировки на случайных списках. на каждой итерации создаётся список случайной длины от 0 до 50 с числами от -100 до 100. сначала результат сортировки сравнивается со встроенной функцией sorted(), затем проверяется, что исходный список не изменился. за каждую успешную проверку увеличивается счётчик checks. в конце функция возвращает количество проверок.

### check_search() 
проверяет линейный и бинарный поиск. создаются случайные списки и искомые значения. для линейного поиска правильный результат определяется с помощью nums.index(), а если элемент отсутствует, используется -1. для бинарного поиска список предварительно сортируется, после чего проверяются существующие и отсутствующие элементы. с помощью assert проверяется правильность возвращаемых индексов и результатов поиска. в конце функция возвращает общее количество проверок.

### check_two_sum(trials=100) 
проверяет оба способа решения задачи two sum. создаются случайные списки и целевые суммы. иногда сумма специально формируется из двух случайных элементов списка, чтобы проверить случай, когда подходящая пара точно существует. затем сравниваются результаты two_sum_brute и two_sum_fast. дополнительно проверяется правильность индексов найденной пары и то, что сумма элементов действительно равна target. функция возвращает количество выполненных проверок.

### main() 
запускает все проверки сортировки, поиска и two sum. результаты каждой проверки складываются в общий счётчик checks, после чего программа выводит количество успешно пройденных проверок в формате OK: ... проверок.


## `bench.py`

```python
import random
import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

LIMIT_N = 10_000  


def make_data(n):
    """Случайный список из n чисел (seed задан один раз в main)."""
    return [random.randint(0, 10 * n) for _ in range(n)]


def bench_sorts(n):
    data = make_data(n)
    rows = []
    t = timeit.timeit(lambda: sorted(data), number=1)
    rows.append(("sort", n, "sorted", t))
    for name, fn in (("bubble", bubble_sort), ("insertion", insertion_sort), ("selection", selection_sort)):
        if n > LIMIT_N:
            rows.append(("sort", n, name, "> 60 с")) 
        else:
            t = timeit.timeit(lambda: fn(data), number=1)
            rows.append(("sort", n, name, t))
    return rows


def bench_search(n=100_000, queries=10_000):
    data = make_data(n)
    xs = [random.choice(data) for _ in range(queries)]  
    rows = []

    def run_linear():
        for x in xs:
            linear_search(data, x)

    t_lin = timeit.timeit(run_linear, number=1)
    rows.append(("search", n, "linear", t_lin))

    t_sort = timeit.timeit(lambda: sorted(data), number=1)
    sorted_data = sorted(data)

    def run_binary():
        for x in xs:
            binary_search(sorted_data, x)

    t_bin = timeit.timeit(run_binary, number=1)
    rows.append(("search", n, "binary", t_bin))
    rows.append(("search", n, "sorted_for_binary", t_sort))
    rows.append(("search", n, "binary+sort", t_bin + t_sort))
    return rows


def bench_two_sum(n):
    data = [random.randint(0, 10**12) for _ in range(n)]
    target = data[-2] + data[-1] 
    rows = []
    t = timeit.timeit(lambda: two_sum_brute(data, target), number=1)
    rows.append(("two_sum", n, "brute", t))
    t = timeit.timeit(lambda: two_sum_fast(data, target), number=1)
    rows.append(("two_sum", n, "fast", t))
    return rows


def print_table(rows):
    print(f"{'task':<10} | {'n':>8} | {'impl':<18} | {'seconds':>10}")
    print("-" * 50)
    for task, n, impl, sec in rows:
        if isinstance(sec, float):
            sec = f"{sec:.6f}"
        print(f"{task:<10} | {n:>8} | {impl:<18} | {sec:>10}")


def main():
    random.seed(42)
    rows = []
    for n in (1_000, 10_000, 100_000):
        rows += bench_sorts(n)
    rows += bench_search()
    for n in (1_000, 10_000):
        rows += bench_two_sum(n)

    print_table(rows)
    csv_rows = []
    for task, n, impl, sec in rows:
        if isinstance(sec, float):
            sec = f"{sec:.6f}"
        csv_rows.append((task, n, impl, sec))
    write_csv(csv_rows, "data/lab07/bench.csv", header=("task", "n", "impl", "seconds"))


if __name__ == "__main__":
    main()
```
в файле bench.py реализовано сравнение скорости работы алгоритмов сортировки, поиска и решения задачи two sum. для измерения времени используется модуль timeit, для создания случайных данных — random, а результаты сохраняются в csv с помощью функции write_csv.

### LIMIT_N = 10_000 
задаёт максимальный размер списка для замера времени собственных алгоритмов сортировки. если список больше этого значения, вместо времени записывается > 60 с.

### make_data(n) 
создаёт и возвращает случайный список из n чисел в диапазоне от 0 до 10 * n.

### bench_sorts(n)
сравнивает скорость сортировки списка с помощью встроенной функции sorted() и трёх собственных алгоритмов: пузырьковой сортировки, сортировки вставками и сортировки выбором. время каждой операции измеряется через timeit.timeit() и сохраняется в список rows. если размер списка превышает установленный лимит, замер собственных алгоритмов пропускается.

### bench_search(n=100_000, queries=10_000)
сравнивает линейный и бинарный поиск. сначала создаётся случайный список и набор искомых значений. затем измеряется время выполнения всех линейных поисков. после этого список сортируется, измеряется время бинарного поиска и отдельно сохраняется время предварительной сортировки. также рассчитывается общее время бинарного поиска вместе с сортировкой.

### bench_two_sum(n)
сравнивает скорость двух способов решения задачи two sum. создаётся список случайных чисел, а целевая сумма определяется как сумма двух последних элементов. затем отдельно измеряется время работы two_sum_brute и two_sum_fast.

### print_table(rows) 
выводит результаты замеров в виде таблицы с четырьмя столбцами: название задачи, размер списка, используемый алгоритм и время выполнения. время округляется до шести знаков после запятой.

### main()
запускает все замеры для разных размеров списков. сначала устанавливается random.seed(42), чтобы случайные данные при повторных запусках были одинаковыми. затем результаты сортировки, поиска и two sum объединяются в общий список и выводятся в терминал с помощью print_table(). после этого данные подготавливаются для csv и сохраняются в файл data/lab07/bench.csv с помощью write_csv().

## результаты
### проверка `check.py`

<img width="451" height="26" alt="ok" src="https://github.com/user-attachments/assets/23caf2fc-e2c3-40a2-90eb-81201c5f58f0" />

### бенчмарк 

вывод  в консоли:

<img width="462" height="278" alt="бенч" src="https://github.com/user-attachments/assets/bf504b5d-4a1a-4a48-924b-6c4e97151e80" />

### bench.csv
```
task,n,impl,seconds
sort,1000,sorted,0.000059
sort,1000,bubble,0.019556
sort,1000,insertion,0.018937
sort,1000,selection,0.029419
sort,10000,sorted,0.000667
sort,10000,bubble,2.012314
sort,10000,insertion,0.972739
sort,10000,selection,0.734074
sort,100000,sorted,0.009092
sort,100000,bubble,> 60 с
sort,100000,insertion,> 60 с
sort,100000,selection,> 60 с
search,100000,linear,5.740291
search,100000,binary,0.010935
search,100000,sorted_for_binary,0.009131
search,100000,binary+sort,0.020066
two_sum,1000,brute,0.013919
two_sum,1000,fast,0.000076
two_sum,10000,brute,1.379792
two_sum,10000,fast,0.000711
```
## выводы
при увеличении размера входных данных в 10 раз время работы пузырьковой сортировки увеличивается примерно в 100 раз, потому что её сложность составляет \(O(n^2)\): при увеличении количества элементов количество сравнений и перестановок растёт примерно пропорционально квадрату размера массива. встроенная функция sorted работает значительно быстрее, так как использует более эффективный алгоритм со сложностью \(O(n \log n)\). поэтому при увеличении размера данных в 10 раз её время работы увеличивается примерно в 12 раз, а не в 100. бинарный поиск без предварительной сортировки использовать нельзя, потому что он определяет, в какой половине массива находится искомый элемент, только если элементы упорядочены. сортировка окупается, если один и тот же массив нужно искать много раз: затраты на сортировку компенсируются быстрыми поисками. если поиск выполняется один раз, предварительная сортировка может оказаться невыгодной.

для проверки правильности программ был запущен файл check.py. он выполнил случайные проверки сортировок, линейного и бинарного поиска, а также двух вариантов решения задачи two_sum. всего было выполнено **1673 проверки**. программа завершилась сообщением `OK: 1673 проверок`, значит, во время тестирования расхождений не обнаружено: все проверенные функции дали ожидаемые результаты, а сортировки не изменили исходные списки. таким образом, тестирование подтвердило корректность реализованных алгоритмов на проверенных наборах данных.
