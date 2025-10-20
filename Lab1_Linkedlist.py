# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 14:00:14 2025

@author: Farhan Shakeel
"""

class Node:
    def __init__(self,item, next=None):
        self.item=item
        self.next = next
class SLList:
    def __init__(self):
        self.sentinel = Node(None)
        self.size=0
    def AddFirst(self,item):
        new_node=Node(item)
        new_node.next = self.sentinel.next
        self.sentinel.next=new_node
        self.size+=1
    def AddLast(self, item):
        new_node = Node(item) # creating a node
        current = self.sentinel
        while current.next:
            current = current.next
        current.next = new_node           
        self.size += 1
    def GetFirst(self):
        temp = self.sentinel.next
        if temp is None:
            return None
        else:
           return temp.item
    def Size(self):
        return self.size
    
   
        
        
        
        
        