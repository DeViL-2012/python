# -*- coding: utf-8 -*-
"""
Created on Tue Dec 30 20:51:32 2025

@author: tarunkumar
"""


# a=list((-5,-4,-3,-1))
# b=[1,2,3,4,5]
# print("array('i',",a[::-1],")")
# print("array('i',",b[::-1],")")
# maxi=max(a)
# print(maxi)



# def fun(arr):
#     if not arr:
#         return None
#     maxi=arr[0]
#     for i in range(len(arr)):
#         if arr[i]>maxi:
#             maxi=arr[i]
#     return maxi

# arr=list(map(int,input().split()))
# print(fun(arr))

               
# from functools import reduce
# num=list(map(int, input().split()))

# maxi=reduce(lambda a, b : a if a > b else b, num)
# print(maxi) 


# from array import array

# def reversed_array(arr):
#     left=0
#     right=len(arr)-1
#     while left < right:
#         arr[left],arr[right]=arr[right],arr[left]
#         left+=1
#         right-=1
#     return arr
# arr=array('i',list(map(int, input().split())))
# print(reversed_array(arr))

# from array import array

# arr=array('i',list(map(int, input().split())))
# arr.reverse()
# print(arr)

s=input()
count={}
maxc=0
res=''

for i in s:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
    if count[i]>maxc or (count[i]==maxc and i>res):
        maxc=count[i]
        res=i
print(res)




















































