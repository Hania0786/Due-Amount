while True:
    bill = float(input("Enter total bill amount: "))
    paid = float(input("Enter amount paid by customer: "))

    if bill < 0 or paid < 0:
        continue

    if paid == bill:
        print("No due amount")
        break

    if paid > bill:
        print("No due amount")
        pass

    if paid < bill:
        print("Customer due amount is:", bill - paid)
        break
