# snake case

# =============================================================================
# t=int(input().strip())
# for _ in range(t):
#     s=input().strip()
#     res=[]
#     for i in range(len(s)):
#         if s[i].isupper():
#             if i!=0:
#                 res.append('_')
#             res.append(s[i].lower())
#         else:
#             res.append(s[i])
#     print("".join(res))
# 
# =============================================================================

# number game

# =============================================================================
# n=int(input().strip())
# arr=list(map(int, input().split()))
# 
# min_val=min(arr)
# max_val=max(arr)
# set_arr=set(arr)
# 
# for num in set_arr:
#     if num not in set_arr:
#         print("NO")
# else:
#     print("YES")
# =============================================================================

# anagram

# =============================================================================
# s1=input().strip()
# s2=input().strip()
# 
# count1=[0]*26
# count2=[0]*26
# 
# for ch in s1:
#     count1[ord(ch)-ord('a')]+=1
#     
# for ch in s2:
#     count2[ord(ch)-ord('a')]+=1
#     
# deletions=0
# for i in range(26):
#     deletions+=abs(count1[i]-count2[i])
#     
# print(deletions)
# =============================================================================

# online taxi

# =============================================================================
# d=int(input().strip())
# oc,of,od=map(float, input().split())
# cs,cb,cm,cd=map(float, input().split())
# 
# if d<=of:
#     online=oc
# else:
#     online=oc+(d-of)*od
#     
# tm=d/cs
# classic=cb+(tm*cm)+(d*cd)
# 
# if online<=classic:
#     print("Online Taxi")
# else:
#     print("Classic Taxi")
# 
# =============================================================================
