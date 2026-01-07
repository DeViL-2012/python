'''from enum import Enum
class color(Enum):
    red=1
    blue=2
    white=3
print(color.red.value)
"""for i in color:
    print(i)"""
colors=[c for c in color]
print(colors)'''

# set operations.
set1={1,2,3,4,5}
set2=set([4,5,6,7,8,8])
print(type(set2))
print(set2)
print(set1.intersection(set2))
print(set1.union(set2))
print(set2.difference(set1))
print(set1.difference(set2))
print(set1.symmetric_difference(set2))
print(set1.issuperset(set2))
print(set1.issubset(set2))
newset=set([2,3,6])
newset2=set([2,3,6,9,12])
print(print(newset.issubset(newset2)))
print(print(newset.issuperset(newset2)))
set1.add(10)
print(set1)
set3=frozenset([5,10,15,20])
set4=frozenset([50,100,105,200])
print(set3)
print(set2.__sizeof__())
print(set4.__sizeof__())
fs = frozenset([1, 2, 3])
print(fs.__sizeof__())  
print(set1.isdisjoint(set4))
print(len(set4 & set3)==0)
print(len(set3))
# a=set(['a','b','a','b','c'])
from collections import Counter
countera=Counter(['a','b','a','b','c'])
b=Counter(set2)
print(b)
print(countera)
print(type(countera))


