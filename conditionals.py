# -*- coding: utf-8 -*-
"""
Created on Mon Dec 29 16:52:00 2025

@author: tarunkumar
"""
# =============================================================================
# from functools import cmp_to_key
# 
# def my_cmp(a,b):
#     return a-b
# 
# numbers=[50,80,9,10]
# numbers.sort(key=cmp_to_key(my_cmp))
# print(numbers)
# 
# =============================================================================
import datetime
def set_date(adate=None):
    if adate is None:
        adate=datetime.date.today()
    print(adate)
dt=set_date()

# comparisions 
print(1>-1<2>0.5<100!=24)  


