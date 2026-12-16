#!/usr/bin/env python3
import sys
if len(sys.argv)==1:
    print("none")
else:
    word=sys.argv[1:]
    for w in word:
        if not w.endswith('ism'):
            print(w+'ism')