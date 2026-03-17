def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    if not isinstance(lst, list):               #check if lst is a list
        print("lst must be a list")             #prints message to notify user that lst must be a list
        
        return                                  #return none
    
    for i in range(len(lst)):                   #use for loop to go through each element in the list
        if lst[i] == find_val:                  #if statement to check if the element matches find_val                                            
            lst[i] = replace_val                #when match, replace it with replace_val
    
    return lst                                  #returns the modified list



# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"





output=find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)                               
print(f"output={output}")                       #output=[1, 5, 3, 4, 5, 5]

output=find_and_replace(["apple", "banana", "apple"], "apple", "orange")
print(f"output={output}")                       #output=['orange', 'banana', 'orange']


# extra test

output=find_and_replace("a", "b", "c")          #lst must be a list
print(f"output={output}")                       #output=None

output=find_and_replace(["...","..","....",".","..."],"...", "|")
print(f"output={output}")                       #output=['|', '..', '....', '.', '|']