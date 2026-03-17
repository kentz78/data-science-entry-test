def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """

    if key in dct:              # Check if key already exists
        print(f"Key '{key}' already exists with value: {dct[key]}")     #print original value
    

    dct[key] = value            # Update the dictionary with the new key-value pair
    
    return dct                  # return updated dictionary



# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26


output=update_dictionary({}, "name", "Alice")                               
print(f"output={output}")                                       #output={'name': 'Alice'}    

output=update_dictionary({"age": 25}, "age", 26)                #Key 'age' already exists with value: 25                              
print(f"output={output}")                                       #output={'age': 26}                                          


# extra test

output=update_dictionary({"age": 25}, "name", "Tom")                                         
print(f"output={output}")                                        #output={'age': 25, 'name': 'Tom'} 

output=update_dictionary({}, "gender", "male")                               
print(f"output={output}")                                        #output={'gender': 'male'}        

output=update_dictionary({"name": "Alice"}, "name", "Jane")      #Key 'name' already exists with value: Alice                               
print(f"output={output}")                                        #output={'name': 'Jane'}       