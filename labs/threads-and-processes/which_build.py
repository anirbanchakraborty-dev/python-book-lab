"""Says whether this Python was built with the lock, and whether it is in use."""

import sys
import sysconfig

free = sysconfig.get_config_var("Py_GIL_DISABLED")
print("built to run without the lock:", bool(free))
print("the lock is in use now:", sys._is_gil_enabled())
