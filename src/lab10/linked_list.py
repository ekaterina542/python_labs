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
