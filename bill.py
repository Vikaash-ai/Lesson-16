def total_cal(bill_amount, tip_perc):
    # define the bill amount and tip_perc
    total = bill_amount*(1 + 0.01*tip_perc)
    total = round(total,2)
    print(f"Please pay this amount${total}")

# display the result
a = int(input("Please enter your bill amount: "))
b = int(input("Please enter your tip percentage: "))

total_cal(a, b)