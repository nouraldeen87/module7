#!/usr/bin/env python3
import sys

if len(sys.argv) == 1:
    print("none")
else:
    word = sys.argv[1:]
    for w in word:
        if w.find('ism') == -1:
            print(w + 'ism')
