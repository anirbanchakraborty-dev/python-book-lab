"""One of three jobs fails, and the others still give their results."""

from concurrent.futures import ThreadPoolExecutor

TEXTS = ["2.50", "free", "4"]

with ThreadPoolExecutor() as pool:
    futures = {text: pool.submit(float, text) for text in TEXTS}

for text, future in futures.items():
    try:
        print(text, "gives", future.result())
    except ValueError as error:
        print(text, "failed:", error)
