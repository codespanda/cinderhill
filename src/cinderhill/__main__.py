"""Start it with: python -m cinderhill mocha tea"""

import sys

from cinderhill.receipt import receipt

print(receipt(sys.argv[1:]))
