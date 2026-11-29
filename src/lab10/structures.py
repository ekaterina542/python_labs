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
