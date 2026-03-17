def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    
    if not isinstance(s, str):              #if statement to check if input is a string
        print("Input must be a string")     #print message to notify user that input is not a string
        
        return                              #return none
    
    reversed_str = ""                       #initialize reversed_str as empty string
    
    for char in s:                          #use for loop to loop through each character in string
        reversed_str = char + reversed_str  #use + operator to concatenate character     
    
    return reversed_str                     #return the reversed string



# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"


output=string_reverse("Hello World")
print(f"output={output}")               #output=dlroW olleH

output=string_reverse("Python")
print(f"output={output}")               #output=nohtyP



# extra test


output=string_reverse("123")
print(f"output={output}")               #output=321 

output=string_reverse(123)              #Input must be a string
print(f"output={output}")               #output=None 
