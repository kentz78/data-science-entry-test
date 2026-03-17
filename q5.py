def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """

    if not (isinstance(num, (int, float, complex)) and isinstance(divisor, (int, float, complex))):         # Check if both arguments are numeric
        
        print("Both num and divisor must be numeric")                # print message to notify user if either of the arguments is non numeric
        
        return                                                       # return none
    

    if divisor == 0:                                                 # Check for division by zero
        
        print("Divisor cannot be zero")                              # print message to notify user that divisor cannot be zero
        
        
        return                                                       # return none
    

    return num % divisor == 0                                        # Check and return divisibility

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3


output=check_divisibility(10, 2)
print(f"output={output}")               #output=True

output=check_divisibility(7, 3)
print(f"output={output}")               #output=False



# extra test


output=check_divisibility(0, 1)         
print(f"output={output}")               #output=True

output=check_divisibility("a", "b")     #Both num and divisor must be numeric
print(f"output={output}")               #output=None

output=check_divisibility("a", 3)       #Both num and divisor must be numeric
print(f"output={output}")               #output=None

output=check_divisibility(4,"b")        #Both num and divisor must be numeric
print(f"output={output}")               #output=None

output=check_divisibility(8,8)
print(f"output={output}")               #output=True

output=check_divisibility(9,3)
print(f"output={output}")               #output=True

output=check_divisibility(3,9)
print(f"output={output}")               #output=True