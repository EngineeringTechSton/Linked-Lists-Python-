# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 12:28:42 2025

@author: Farhan Shakeel
"""

class Node:
    def __init__(self, item, prev=None, next=None):
        self.item = item
        self.prev = prev
        self.next = next
class DLList:
    def __init__(self):
        self.sentinel = Node(None)
        self.sentinel.next=self.sentinel
        self.sentinel.prev = self.sentinel
        self.size = 0
    def insert_First(self, item):
        new_node = Node(item)
        new_node.next=self.sentinel.next
        self.sentinel.next.prev=new_node
        self.sentinel.next=new_node
        new_node.prev=self.sentinel
        self.size+=1
    def insert_last(self, item):
        new_node = Node(item)
        new_node.next = self.sentinel
        self.sentinel.prev.next = new_node
        new_node.prev=self.sentinel.prev
        self.sentinel.prev=new_node
        self.size+=1
    def toList(self):
        lis = []
        current = self.sentinel.next
        while current != self.sentinel:
            lis.append(current.item)
            current=current.next
        return lis  
    def is_empty(self):
        return self.sentinel.next == self.sentinel and self.sentinel.prev == self.sentinel
    
    # def length(self):         # time consuming
    #     count = 0
    #     current =self.sentinel
    #     while current.next != self.sentinel:
    #         count+=1
    #         current=current.next
    #     return count    
    def length(self):
        return self.size
    def get_at(self, index):
        current =self.sentinel.next
        count = 0
        if index<0:
            raise IndexError("Index can't be negative")
        if self.sentinel is None:
            return None
        while count<index:
            current=current.next
            count +=1
            if current == self.sentinel:
                raise IndexError("Index out of range")
        return current.item
    def delete_first(self):
        if self.sentinel.next == self.sentinel:
            return
        first_node=self.sentinel.next
        if first_node.next ==self.sentinel:
            self.sentinel.next=self.sentinel
            self.sentinel.prev=self.sentinel
        else:
            self.sentinel.next= first_node.next
            first_node.next.prev = self.sentinel
            return first_node.item
    def delete_last(self):
        if self.sentinel.next == self.sentinel:
            print("List is empty, Nothing to remove")
            return
        last_node=self.sentinel.prev
        self.sentinel.prev = last_node.prev
        last_node.prev.next = self.sentinel
        return last_node.item
# Delete Test 
def deletetest():
    d=DLList()
    d.insert_last(5)
    d.insert_last(7)
    d.insert_last(1)
    d.insert_First(9) 
    print(d.toList())
    # Deletion
    d.delete_first()
    d.delete_last()
    print(d.toList())
    return
deletetest()

def comprehensive_test():
    dll = DLList()
    # Test empty list properties
    assert dll.is_empty() == True
    assert dll.length() == 0
    assert dll.toList() == []
    # Test mixed insertions
    dll.insert_First(3)
    dll.insert_last(5)
    dll.insert_First(1)
    dll.insert_last(7)
    # Verify state
    assert dll.toList() == [1, 3, 5, 7]
    assert dll.length() == 4
    assert dll.is_empty() == False
    # Test get_at with mixed operations
    assert dll.get_at(0) == 1
    assert dll.get_at(2) == 5
    assert dll.get_at(3) == 7
    # assert dll.get_at(4) == None # Invalid index
    # Test mixed deletions
    assert dll.delete_first() == 1
    assert dll.delete_last() == 7
    assert dll.toList() == [3, 5]
    # Test edge cases
    dll.delete_first()
    dll.delete_last()
    assert dll.is_empty() == True
    assert dll.delete_first() == None
    print("All comprehensive tests passed!")
comprehensive_test()        
            
# d = DLList()
# d.insert_last(5)
# d.insert_last(9)
# d.insert_last(10)
# d.insert_First(3)     
# print(d.toList())
# print(d.length())
# print(d.is_empty())
# print(d.get_at(2))
# d.delete_first()
# print(d.toList())
# d.delete_last()
# print(d.toList())


