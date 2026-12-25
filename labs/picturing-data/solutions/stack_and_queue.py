"""Puts in and takes out the same things from a stack and from a queue."""

from tables import show

stack = []
queue = []
rows = []
for action in ["put A", "put B", "put C", "take", "put D", "take", "take"]:
    if action == "take":
        from_stack = stack.pop()
        from_queue = queue.pop(0)
    else:
        from_stack = from_queue = "–"
        stack.append(action[-1])
        queue.append(action[-1])
    rows.append([action, " ".join(stack), from_stack, " ".join(queue), from_queue])
show(["Action", "Stack", "Taken", "Queue", "Taken"], rows)
