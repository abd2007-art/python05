#!/usr/bin/env python3

num =[2, 8, 9, 48, 8, 22, -12, 2]

print(num) 

new_num = []

for n in num:
    if n > 5:
        new_num.append(n+2)

print(set(new_num))


