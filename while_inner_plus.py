#!/usr/bin/env python
# coding: utf-8

# In[2]:


input_list=[1,2,3,4,[5,6,7,[8,9]]] 
def inner_list_plus_one(input_list):
    current = input_list # this variable current is assigned to the input)list;use to go deeper into the nested lists 
    while any(isinstance(item, list) for item in current):  # check if any element in current* is a list and search until we reach the deepest list in inputlist
        for item in current:
            if isinstance(item, list):   # tests if the current item in for loop is a list with the isinstance() function. 
                current = item           #updated my current variable to move keep moving through the nested list(item) to get to the deepest list 
                break                    #break functions as an exit strategy for the "for' loop after finding the first nested list.
    return[x + 1 for x in current]       #creates the new list with the +1 for the deepest list 
result = inner_list_plus_one(input_list) #reference to intital function 
print(result) 


# In[ ]:




