# tempcheck

Checks the temperature log of one sensor and reports each day, the gaps, the temperatures outside a range and the lines that cannot be read.

    tempcheck march.csv --low 12 --high 28

The exit code is 0 for a clean log, 1 for a log with something to report and 2 for a log that could not be checked.
