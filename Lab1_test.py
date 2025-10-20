# -*- coding: utf-8 -*-
"""
Created on Sun Oct  5 17:31:43 2025

@author: Farhan Shakeel
"""

from Lab1_Linkedlist import *

L=SLList()
L.AddFirst(5)
L.AddFirst(10)
L.AddLast(20)
print(f"The first element of List is {L.GetFirst()}")
print(f"Size of List is {L.Size()}")
print(L.sentinel.next.item)        
assert(L.sentinel.next.item == 10) 