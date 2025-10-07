#!/usr/bin/env python
# coding: utf-8

# In[2]:


input_list=[1,2,3,4,[5,6,7,[8,9]]]
def inner_list_plus_one(input_list):
    if not any(isinstance (item,list) for item in input_list):    #"not" negates, so the condition is true if no items are list so when it gets to 8,9 it stops 
        return[x+1 for x in input_list]                           #creates a new list where each elment (8,9) is added by 1 
    for item in input_list:             # checks each item the input list 
            if isinstance(item, list):  #checks if the "item" in the for loop is a list 
                return inner_list_plus_one(item)  # recursion 
result = inner_list_plus_one(input_list)
print(result) 


# In[ ]:




