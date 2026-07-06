import sys

from .core import test

HELP="""
MicroLatency v0.1

Usage

python3 -m microlatency <host>

Example

python3 -m microlatency google.com
"""

def main():

    args=sys.argv[1:]

    if not args:
        print(HELP)
        return

    test(args[0])
