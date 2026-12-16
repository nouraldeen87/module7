#!/usr/bin/env python3
import sys
if len(sys.argv)==1:
    print("none")
else:
    first_number=int(sys.argv[1])
    last_number=int(sys.argv[2])
    new_list=[]
    for i in range(first_number,last_number+1):
        new_list.append(i)
        print(new_list)
