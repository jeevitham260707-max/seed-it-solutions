"""
Problem: Q268 - Missing Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

nums=list(map(int,input().strip("[]").split(",")))
n=len(nums)
total=n*(n+1)//2
print(total-sum(nums))
