def cube(number):
    return number*number*number

def by_three(number):
    if number%3==0:
        return cube(number)
    else:
        return False
    
a = int(input("Enter the number: "))
print("Your number is: ", a)
print(by_three(a))