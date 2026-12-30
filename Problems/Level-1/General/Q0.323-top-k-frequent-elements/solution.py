"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
k=int(input())
b=[]
for i in a:
  if i not in b:
    b.append(i)
b.sort(key=a.count, reverse=True)
print(*b[:k])
