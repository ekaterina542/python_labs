# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки
## задание A - реализация стека и очереди `structures.py`
```python

from collections import deque


def stack_push(st, item):
    st.append(item)


def stack_pop(st):
    if not st:
        raise IndexError("stack is empty")
    return st.pop()


def stack_peek(st):
    if not st:
        return None
    return st[-1]


def stack_is_empty(st):
    return not st


def queue_enqueue(q, item):
    q.append(item)


def queue_dequeue(q):
    if not q:
        raise IndexError("queue is empty")
    return q.popleft()


def queue_peek(q):
    if not q:
        return None
    return q[0]


def queue_is_empty(q):
    return not q


def is_balanced(s: str) -> bool:
    stack = []
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False

    return not stack

```
в этом файле реализованы стек, очередь и проверка правильности скобочной последовательности.

### стек

#### `stack_push(st, item)`
добавляет новый элемент в конец списка с помощью append(). последний элемент списка считается вершиной стека, поэтому именно туда добавляются новые значения. операция выполняется за O(1) амортизированно.

#### `stack_pop(st)`
сначала проверяет, не пустой ли стек. если список пустой, выбрасывает IndexError с сообщением stack is empty. если элементы есть, метод pop() удаляет последний элемент списка и возвращает его.

#### `stack_peek(st)` 
проверяет, есть ли элементы в стеке. если стек пустой, возвращает None. если нет, возвращает последний элемент через st[-1], но не удаляет его.

#### `stack_is_empty(st)` 
проверяет, пустой ли список. выражение not st возвращает True, если список пустой, и False, если в нём есть элементы.

### очередь

#### `queue_enqueue(q, item)` 
добавляет элемент в конец очереди с помощью append(). очередь реализована через deque, поэтому добавление выполняется за O(1).

#### `queue_dequeue(q)` 
сначала проверяет, пустая ли очередь. если она пустая, выбрасывает IndexError с сообщением queue is empty. если элементы есть, popleft() удаляет первый элемент слева и возвращает его.

#### `queue_peek(q)`
возвращает первый элемент очереди через q[0], не удаляя его. если очередь пустая, возвращает None.

#### `queue_is_empty(q)` 
проверяет, пустая ли очередь с помощью not q. если элементов нет, возвращает True.

### проверка скобок

#### `is_balanced(s)` 
проверяет, правильно ли расставлены круглые, квадратные и фигурные скобки. сначала создаётся пустой стек и словарь pairs, в котором для каждой закрывающей скобки указана соответствующая открывающая. затем функция проходит по строке посимвольно. если встречается открывающая скобка, она добавляется в стек. если встречается закрывающая, функция проверяет, есть ли что удалить из стека и совпадает ли последняя открывающая скобка с нужной. если скобки не совпадают, возвращается False. в конце проверяется, пустой ли стек. если пустой, значит все скобки закрыты правильно, и функция возвращает True. остальные символы игнорируются.

## задание B - реализация односвязного списка `linked_list.py`

```python

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    head = None

    for value in reversed(values):
        head = Node(value, head)

    return head


def ll_to_list(head):
    result = []
    current = head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result


def ll_length(head):
    count = 0
    current = head

    while current is not None:
        count += 1
        current = current.next

    return count


def ll_prepend(head, value):
    return Node(value, head)


def ll_append(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    current = head

    while current.next is not None:
        current = current.next

    current.next = new_node
    return head


def ll_insert(head, idx, value):
    if idx < 0:
        raise IndexError("index out of range")

    if idx == 0:
        return ll_prepend(head, value)

    current = head

    for _ in range(idx - 1):
        if current is None:
            raise IndexError("index out of range")
        current = current.next

    if current is None:
        raise IndexError("index out of range")

    current.next = Node(value, current.next)
    return head


def ll_remove(head, value):
    if head is None:
        raise ValueError("value not found")

    if head.value == value:
        return head.next

    current = head

    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next
            return head

        current = current.next

    raise ValueError("value not found")


def ll_reverse(head):
    prev = None
    current = head

    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt

    return prev


def ll_repr(head):
    if head is None:
        return "None"

    result = []
    current = head

    while current is not None:
        result.append(f"[{current.value}]")
        current = current.next

    return " -> ".join(result) + " -> None"
```
в этом файле реализован односвязный список. он состоит из узлов, каждый из которых хранит значение и ссылку на следующий узел. сам список хранится через ссылку на первый узел, который называется головой.

### `Node(value, next=None)` 
создаёт один узел списка. в self.value записывается значение узла, а в self.next — ссылка на следующий узел. если следующий узел не передан, по умолчанию записывается None. у класса есть только конструктор, всё остальное реализовано отдельными функциями.

### `ll_from_list(values)` 
превращает обычный список Python в связный. сначала создаётся пустая голова head = None. затем функция проходит по значениям в обратном порядке с помощью reversed(). для каждого значения создаётся новый узел, который ссылается на предыдущую голову. после этого новая голова записывается в head. в конце возвращается ссылка на первый узел.

### `ll_to_list(head)` 
превращает связный список обратно в обычный список Python. сначала создаётся пустой список result, затем переменная current устанавливается на первый узел. пока текущий узел существует, его значение добавляется в result, а current перемещается к следующему узлу через current.next. в конце возвращается готовый список.

### `ll_length(head)` 
считает количество узлов. сначала счётчик count равен нулю. затем функция проходит по всем узлам от головы до конца, каждый раз увеличивая счётчик на единицу. когда current становится равным None, обход заканчивается и возвращается количество узлов.

### `ll_prepend(head, value)` 
добавляет новый узел в начало связного списка. создаётся новый объект Node, в который передаётся новое значение и старая голова. затем этот узел возвращается как новая голова списка. старый список не нужно обходить, поэтому операция выполняется за O(1).

### `ll_append(head, value)` 
добавляет новый узел в конец списка. сначала создаётся новый узел. если список пустой, этот узел сразу возвращается как голова. если список не пустой, переменная current устанавливается на первый узел. с помощью цикла функция переходит к следующему узлу, пока не найдёт последний, у которого next равен None. после этого ссылка последнего узла меняется на новый узел. в конце возвращается исходная голова.

### `ll_insert(head, idx, value)` 
вставляет новый узел по указанному индексу. сначала проверяется, не отрицательный ли индекс. если индекс равен нулю, вызывается ll_prepend(), потому что элемент нужно добавить в начало. в остальных случаях функция проходит до узла перед нужной позицией. если индекс выходит за границы списка, выбрасывается IndexError. затем создаётся новый узел, который ссылается на следующий узел текущего элемента. ссылка текущего узла заменяется на новый узел.

### `ll_remove(head, value)` 
удаляет первое вхождение указанного значения. сначала проверяется, пустой ли список. если список пустой, выбрасывается ValueError. затем проверяется голова: если в ней находится нужное значение, возвращается следующий узел, который становится новой головой. если значение находится дальше, функция проходит по списку и проверяет следующий узел. когда нужное значение найдено, ссылка текущего узла меняется так, чтобы пропустить удаляемый узел. если значение не найдено, выбрасывается ValueError.

### `ll_reverse(head)` 
разворачивает связный список в обратном порядке. для этого используются три переменные: prev, current и nxt. prev хранит предыдущий узел, current — текущий, а nxt временно сохраняет следующий узел, чтобы не потерять оставшуюся часть списка. на каждом шаге ссылка текущего узла меняется на предыдущий. затем все три переменные перемещаются дальше. когда обход заканчивается, prev становится новой головой списка и возвращается из функции.

### `ll_repr(head)` 
создаёт строковое представление связного списка. если голова равна None, функция сразу возвращает строку None. иначе создаётся пустой список result. функция проходит по всем узлам и добавляет их значения в формате [значение]. затем элементы объединяются через -> с помощью join(), а в конец добавляется  -> None.

## задание C - бенчмарки `bench.py`
```python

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
```

в этом файле находятся бенчмарки, которые сравнивают скорость работы обычного списка, очереди deque и связного списка.
### `bench_queue(n)` 
сравнивает удаление элементов из начала обычного списка и deque. внутри создаются две функции: первая создаёт список из n элементов и n раз удаляет первый элемент через pop(0), вторая делает то же самое с deque, используя popleft(). затем с помощью timeit.timeit() измеряется время выполнения каждой функции. в конце возвращаются оба результата.

### `bench_prepend(n)` 
сравнивает добавление элементов в начало обычного списка и связного списка. первая внутренняя функция создаёт обычный список и добавляет в него элементы через insert(0, i). вторая начинает с пустого связного списка и добавляет каждый новый элемент через ll_prepend(), каждый раз обновляя голову. затем измеряется время выполнения обеих функций, и возвращаются результаты.

### `run_benchmarks()` 
запускает все измерения для двух размеров: 10 000 и 100 000 элементов. для каждого размера вызывает bench_queue() и bench_prepend(). полученные времена выводятся в виде таблицы. также вычисляется отношение времени обычного списка ко времени deque или связного списка, чтобы было видно, во сколько раз один способ медленнее другого. все результаты сохраняются в файл data/lab10/bench.csv.
## запуск бенчмарков

<img width="511" height="74" alt="Снимок экрана — 2026-11-29 в 7 16 20 PM" src="https://github.com/user-attachments/assets/94f99010-4f26-4e8a-926e-3fddddc76435" />

### csv файл
```
operation,n,list_seconds,deque_or_linked_seconds,ratio
queue,10000,0.007197250000899658,0.0002962500002468005,24.29451475072999
prepend,10000,0.00863233300333377,0.0010066250106319785,8.57552009155249
queue,100000,0.6380262080056127,0.002176665992010385,293.1208602273089
prepend,100000,0.7122654999984661,0.00751641699753236,94.76130718030983
```

## выводы

при удалении элементов из начала обычного списка используется pop(0). после удаления Python приходится сдвигать остальные элементы, поэтому операция имеет сложность O(n). у deque для удаления первого элемента используется popleft(), который работает за O(1) и не требует сдвига остальных элементов. в моих измерениях при 10 000 элементов обычный список оказался медленнее примерно в 24 раза, а при 100 000 элементов — примерно в 293 раза.
при добавлении элементов в начало обычного списка используется insert(0, x). эта операция тоже требует сдвигать остальные элементы, поэтому её сложность O(n). в связном списке функция ll_prepend() просто создаёт новый узел и связывает его со старой головой, поэтому работает за O(1). в моих измерениях при 10 000 элементов связный список оказался быстрее примерно в 8,6 раза, а при 100 000 элементов — примерно в 94,8 раза.
в результате работы я реализовала стек, очередь и односвязный список, проверила их работу и сравнила производительность разных структур данных. бенчмарки показали, что правильный выбор структуры данных может значительно влиять на скорость выполнения программы.



