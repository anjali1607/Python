# Python Slicing and Pandas Loc functions are two different things.

# Note : if stepper is not explicitly given then by default it is always considered as 1 by default
# even if the starting value and end values are negative.

# When specified, Note: Last value is always excluded


# Start value ---> Included
# End value ---> Excluded

# Index based is different from Label based indexing(which happens in pandas loc function).
# Applies on iterators like lists, strings, tuples, sets, integers.

######################################################################################################################
# Default Values for Python Slice [start:stop:step]
#####################################################################################################################
# Below is the core concept for Slicing


# Default Values for Python Slice [start:stop:step]
# Component	Default (when omitted)	Meaning --> Traversing depends on the stepper
# If stepper = 1 (positive) print forward direction
# start 	0 (if step is positive)
# End       len(sequence/df)  excluded in all cases



# Only if  we want to reverse the iterator:
# If stepper = -1 (negative) print backward direction
# start 	-1 (by default interpreted by python)
# End       -len(sequence/df)-1

#################################################################################
# Explanation of above calculation
# # (if stepper is negative).	Where slicing stops result prints backwards direction

#  -len(sequence)-1 is automatically interpreted by python. As the rule says- by default it can be "none" means no values.
#because if step is (-negative) it by default knows towards the beggining of the indexes from the end 

# If stepper is positive then by default the star value id 0 & end value is len(sequence) prints forward direction

# If stepper is negative then by default the star value id -1 & end value is -len(sequence)-1 prints backward direction

# stepper		-How many indices to skip each time


products = ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']

print(products[0:5:1])  # Output: ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']
print(products[0:5])    # Output: ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']
print(products[:5])     # Output: ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']
print(products[::1])    # Output: ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']       

print(products[-1:-6:-1])  # Output: ['Smartwatch', 'Desktop', 'Smartphone', 'Tablet', 'Laptop'] Rversing the list
print(products[-1::-1])    # Output: ['Smartwatch', 'Desktop', 'Smartphone', 'Tablet', 'Laptop'] Rversing the list
print(products[::-1])      # Output: ['Smartwatch', 'Desktop', 'Smartphone', 'Tablet', 'Laptop'] Rversing the list


print(products[1:4:1])  # Output: ['Tablet', 'Smartphone', 'Desktop']
print(products[1:4])    # Output: ['Tablet', 'Smartphone', 'Desktop']
print(products[-4:-1])  # Output: ['Tablet', 'Smartphone', 'Desktop'] Note stepper is 1 by default
print(products[-4:-1:1])# Output: ['Tablet', 'Smartphone', 'Desktop'] Note stepper is 1 by default          
print(products[4:1:-1])  # Output: ['Smartwatch', 'Desktop', 'Smartphone'] Reversing the list
print(products[4:1])    # Output: []  Empty list as stepper is 1 by default and start index is greater than end index
print(products[-1:-4:-1])# Output: ['Smartwatch', 'Desktop', 'Smartphone'] Reversing the list
print(products[-1:-4])  # Output: []  Empty list as stepper is 1 by default and start index is greater than end index
print(products[::2])    # Output: ['Laptop', 'Smartphone', 'Smartwatch'] Skipping every 2nd item
print(products[::-2])   # Output: ['Smartwatch', 'Smartphone', 'Laptop'] Reversing and skipping every 2nd item      
print(products[1::2])   # Output: ['Tablet', 'Desktop'] Starting from index 1 and skipping every 2nd item
print(products[-2::-2]) # Output: ['Desktop', 'Tablet'] Starting from second        
# last item and skipping every 2nd item in reverse order
##############################################################################################
print(products[::])     # Output: ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch'] Default stepper is 1
##############################################################################################
print(products[-3::])   # Output: ['Smartphone', 'Desktop', 'Smartwatch'] Starting from index -3 to end
print(products[-3:])    # Output: ['Smartphone', 'Desktop', 'Smartwatch'] Starting from index -3 to end
print(products[2:])     # Output: ['Smartphone', 'Desktop', 'Smartwatch'] Starting from index 2 to end
print(products[:3])     # Output: ['Laptop', 'Tablet', 'Smartphone']            Ending at index 3 (excluded)    

