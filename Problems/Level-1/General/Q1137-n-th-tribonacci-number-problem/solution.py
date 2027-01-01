"""
Problem: Q1137 - N-th Tribonacci Number Problem
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

import json
n=json.loads(input())[0]
a,b,c=0,1,1
for i in range(3,n+1):
  d=a+b+c
  a=b
  b=c
  c=d
if(n==0):
  print(0)
elif(n==1 or n==2):
  print(1)
else:
  print(c)
