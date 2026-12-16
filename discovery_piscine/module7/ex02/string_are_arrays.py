#!/usr/bin/env python3
import sys
import re

word=sys.argv[1]
match=re.findall(re.escape("z"),word)
if len(sys.argv)==1:
    print("none")
elif match:
    print("".join(match))
else:
    print("none")