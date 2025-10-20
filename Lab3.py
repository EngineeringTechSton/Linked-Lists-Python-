# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 17:22:35 2025

@author: Farhan Shakeel
"""



class array_seq:
    def __init__(self):
        self.items = [0]*4
        self.size = 0
        self.capacity = len(self.items)
    def insert_last(self, item):
        # if self.size ==self.capacity:
        #     print(f"Size is Full, Item {item} Can't insert !")
        #     return 
                        #insert last with resizing 
        if self.size==self.capacity:
            new_capacity = self.capacity * 2
            self.resizing(new_capacity)
            self.items[self.size]=item
            self.size+=1
        else:        
            self.items[self.size]=item
            self.size+=1
    def get_last(self) :
        if self.size==0:
            print("List is empty !")
            return
        return self.items[self.size-1]
    def get_at(self,i):
        if i>= self.size:    
            return "Invalid index"
        elif i< -self.size:
            return "Invalid index"
        elif i<0:
            i=self.size+i
        return self.items[i]
    def length(self):
        return self.size
    def delete_last(self):
        if self.size==0:
            print("List is Already empty !")
            return
        self.items[self.size-1]=0
        self.size-=1
        
        if self.size/self.capacity<0.25:
            new_capacity = (int(self.capacity/2))
            self.resizing(new_capacity)
        
    def resizing(self,new_capacity):
        new_array = [0]*new_capacity
        for i in range(self.size):
            new_array[i]=self.items[i]
        self.items = new_array 
        self.capacity=new_capacity
    
        
            
        
        
        
        
arr = array_seq()
arr.insert_last(3)
arr.insert_last(5)    
arr.insert_last(7)
arr.insert_last(9)
arr.insert_last(11)
arr.insert_last(12)
print(f"Last item is : {arr.get_last()}")
print(f"At index -4:       item is {arr.get_at(-4)}")
print(f"Lenth of array is {arr.length()}")
arr.delete_last()
arr.delete_last()
arr.delete_last()
arr.delete_last()
arr.delete_last()
print(f"Length of array after deletion is:  {arr.length()}")
print(f"Last item is : {arr.get_last()}")
print(f"The capacity of array is {arr.capacity}")


    
