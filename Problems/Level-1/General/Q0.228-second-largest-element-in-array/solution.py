"""
Problem: Q0.228 - Second Largest Element in Array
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
print(a[-2])
