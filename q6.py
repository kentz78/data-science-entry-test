def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """

    i = 0                                       #initialize index i as 0
    while i < len(lst):                         #using while loop to loop through each element in the list using index
        # Check if element is numeric
        if isinstance(lst[i], (int, float)):    #check if it is a number    
            if lst[i] < 0:                      #check if it is a negative number
                return lst[i]                   #if negative number detected, return this number and exit function
        i += 1
    return "No negatives"                       #if no negative number found in list return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]


output=find_first_negative([3, 5, -1, 7, -2, 8])
print(f"output={output}")                               #output=-1 

output=find_first_negative([2, 10, 7, 0])
print(f"output={output}")                               #output=No negatives 


# extra test

output=find_first_negative([0, 0, 0, 0])
print(f"output={output}")                               #output=No negatives 

output=find_first_negative([-9999, -999, -99, -9, 9 ,99,999,9999])
print(f"output={output}")                               #output=-9999 

output=find_first_negative([9999, 999, 99, 9, 9 ,-99,999,9999])
print(f"output={output}")                               #output=-99
