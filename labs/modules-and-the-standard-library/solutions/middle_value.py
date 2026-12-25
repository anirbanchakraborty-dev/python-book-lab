import statistics
import sys

numbers = [float(word) for word in sys.argv[1:]]
if not numbers:
    print("Usage: python3 middle_value.py NUMBER ...", file=sys.stderr)
    sys.exit(1)
print("mean  ", statistics.mean(numbers))
print("median", statistics.median(numbers))
