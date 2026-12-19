amount = float(input("Enter order amount: "))
member = input("Are you a member? (yes/no): ").lower()

if amount < 0 or amount > 100000:
    print("Invalid order amount")
else:
    if amount >= 5000:
        percent = 15
        status = "Eligible for 15% discount"
    elif member == "yes" and amount >= 2000:
        percent = 10
        status = "Eligible for 10% member discount"
    else:
        percent = 0
        status = "No discount"

    discount = amount * percent / 100
    final = amount - discount

    print("Original amount:", amount)
    print("Discount amount:", discount)
    print("Final payable amount:", final)
    print("Status:", status)
