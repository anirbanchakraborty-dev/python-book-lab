import statistics

minutes = [31, 28, 33, 28, 95]
print("mean  ", statistics.mean(minutes))
print("median", statistics.median(minutes))
print("mode  ", statistics.mode(minutes))
print(f"spread {statistics.stdev(minutes):.1f}")
