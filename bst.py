# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 09:06:18 2025

@author: tarunkumar
"""
from collections import deque

class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def insert(self,data):
        if self.data:
            if data<self.data:
                if self.left is None:
                    self.left=Node(data)
                else:
                    self.left.insert(data)
            else:
                if self.right is None:
                    self.right=Node(data)
                else:
                    self.right.insert(data)
                    

                    
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data ,end=" ",)
        inorder(root.right)
        
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data,end=" ")
        

def level(root):
    if root is None:
        return 0
    q=deque([root])
    while q:
        node=q.popleft()
        print(node.data,end=" ")
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
        

       

        
        
def size(root):
    if root is None:
        return 0
    return 1+size(root.left)+size(root.right)
        
        
n1=Node(27)
n1.insert(14)
n1.insert(35)
n1.insert(10)
n1.insert(19)
n1.insert(32)
n1.insert(45)
postorder(n1)
print()
inorder(n1)
print()
print(size(n1))
print()
level(n1)