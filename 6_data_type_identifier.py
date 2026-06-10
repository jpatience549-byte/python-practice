value = input("Enter a value: ")
if value.isdigit(): # Check if the value consists of digits only, which indicates it's an integer
    print("The value is an integer.")
elif "." in value: # Check if the value contains a dot, which is a common characteristic of a float
    print("The value is a float.")
else:
    print("The value is a string.")