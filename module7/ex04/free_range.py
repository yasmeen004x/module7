#!/usr/bin/env python3
import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print("none")
    else:
        if a < b:
            print(list(range(a, b + 1)))
        else:
            print("none")
