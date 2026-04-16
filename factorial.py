def factorial(x):
    """The factorial function is the reculsive function"""
    
    if x==0 or x==1:
        return 1
    else:
        # calling the function inside the function
        return x*factorial(x-1)
    
# display the results
print(f"This is what the factorial functions does: {factorial.__doc__}")
a = int(input("Enter the number: "))
print(f"The factorial of the number is {factorial(a)}")