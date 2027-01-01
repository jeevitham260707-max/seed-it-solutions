"""
Problem: Q0.240 - Check Consecutive Elements in Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
a.sort()
for i in range(1,n):
  if(a[i]!=a[i-1]+1):
    print("No")
    break
else:
  print("Yes")
