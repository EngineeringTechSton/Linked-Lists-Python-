# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 10:13:53 2025

@author: Farhan Shakeel
"""

# Task: 1
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[-1]
    def is_empty(self):
        return len(self.items) == 0
s = Stack()
s.push(5)
s.push(10)
s.push(15)
print(s.peek())
print(s.pop())
print(s.items)
print(s.is_empty())

# Task : 2
def palindrome(s):
    s=s.lower()
    if s == s[::-1]:
        print("It is palindrome")
    else:
        print("No, it is not palindrome")
        
palindrome("arhrA")        