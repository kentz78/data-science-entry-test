def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

    if not isinstance(x, (int, float, complex)) and not isinstance(y, (int, float, complex)):   #if statement to check for both x and y are not numeric
        
        #print("both X and Y are non numberic")
        
        return -1   #returns -1 when both x and y are not numeric
                
    else:

        if isinstance(x, (int, float, complex)) and isinstance(y, (int, float, complex)):  #if statement to check for both x and y are numeric
            
            
            x, y = y, x                         # Swap using tuple unpacking (this only uses x and y as variables)
            
            print(f"x = {x}, y = {y}")          # Print the swapped values only when both x and y are numberic
            
            
        else:                                   # further check to determine x or y are not numberic
            
                
                """
                if not isinstance(x, (int, float, complex)):
            
                    print(f"x = {x} is not numberic")      
                
                else:
            
                    print(f"y = {y} is not numberic")

                """



# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

z=swap("Apple", 10)
print(f"z = {z}")           #Return none 


z=swap(9, 17)               #prints "x = 17, y = 9"
print(f"z = {z}")           #Return none 


# extra test

z=swap(1,2)                 #prints "x = 2, y = 1"
print(f"z = {z}")           #Return none    

z=swap(10,"orange")
print(f"z = {z}")           #Return none 

z=swap("Apple", "banana")   
print(f"z = {z}")           #Return -1 

z=swap(9.1, 18.7)           #prints "x = 18.7, y = 9.1"
print(f"z = {z}")           #Return none 