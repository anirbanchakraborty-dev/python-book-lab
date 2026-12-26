"""Checks several logs and ends with the most serious exit code."""

import sys

from tempcheck.__main__ import main

codes = []
for name in sys.argv[1:]:
    print("Log:", name)
    codes.append(main([name]))
    print("Exit code:", codes[-1])
    print()
sys.exit(max(codes, default=2))
