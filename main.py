#Write a program to create a set and perform the following operations on that set- 1. Create a set with integer elements 2.
# Create a set with mixed data type elements 3. Create another set with elements - 1, 2, 3, 4, 3, 2 4. Create a set from a list with elements - [1, 2, 3, 2] 5.
 #Print the set after removing the first element from this set - [0, 1, 3, 4, 5]

set_1 = {1, 2, 2.5, "Sid"}
set_2 = {1, 2, 3, 4, 3, 2, }
list_3 = [1 ,2 , 3 ,2] 
set_3 = set(list_3)
set_4 = {0, 1, 3, 4, 5}
set_4.remove(0)
print(set_1)
print(set_2)
print(set_3)
print(set_4)