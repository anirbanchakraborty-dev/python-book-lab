"""Keeps each Fibonacci number in a dictionary once it is known."""

answers = {}
calls = 0


def fibonacci(n):
    global calls
    calls += 1
    if n in answers:
        print(f"{n} looked up: {answers[n]}")
        return answers[n]
    answer = n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)
    answers[n] = answer
    print(f"{n} stored: {answer}")
    return answer


print("answer:", fibonacci(6))
print("calls:", calls)
print("answers kept:", answers)
