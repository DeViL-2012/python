# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 10:01:22 2025

@author: tarunkumar
"""

q=list(map(int, input().split()))
k=int(input())
s=[]
for p in range(k):
    s.append(q.pop(0))
while(s):
    q.append(s.pop())
for p in range(len(q)-k):
    q.append(q.pop(0))
    
print(q)