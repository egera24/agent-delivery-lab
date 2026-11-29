"""Keep the repository root on sys.path so `import labcalc` works under pytest."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
