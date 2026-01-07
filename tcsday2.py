# from array import array
# arr=array('i',map(int, input().split()))
# arr.reverse()
# print(arr)

# from array import array
# def reversed(arr):
#     left=0
#     right=len(arr)-1
#     while left<right:
#         arr[left],arr[right]=arr[right],arr[left]
#         left+=1
#         right-=1
#     return arr
# arr=array('i',map(int,input().split()))
# print(reversed(arr))

# from functools import reduce
# arr=list(map(int,input().split()))
# maxi=reduce(lambda a,b:a if a>b else b, arr)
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

# s1=input()
# s2=input()

# mid=len(s1)//2
# res=s1[:mid]+s2+s1[mid:]
# print(res)


# s=input().strip()
# otp=""
# for i in range(len(s)):
#     if i%2==1:
#         d=int(s[i])
#         otp+=str(d*d)
# if len(otp)<4:
#     print(-1)
# else:
#     print(otp[:4])


s=input()
count={}
maxc=0
res=""
for i in s:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
    if count[i]>maxc or (count[i]==maxc and i>res):
        maxc=count[i]
        res=i
print(res)