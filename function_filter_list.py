#!/usr/bin/env python
# coding: utf-8

# In[3]:


input_list = [1,2,3,4,5,6,7,8,9]
threshold = 6                   # setting the threshold to 6 
def below_threshold(input_list,threshold):           #defining the function 
    return[x for x in input_list if x<= threshold]  #x reps. each element of the input list. This is set the rule that the element in the list has to be leass than or equal to one. 

three_a = below_threshold(input_list, threshold)
print(three_a)


# In[ ]:




