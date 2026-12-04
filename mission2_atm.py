#PIN check (3 times chance)

#cash withdrawal rules verification
 #৳1000/৳500 note calculation
#building the brain of an ATM using while loop, // and %.


Total_atm_money = 25000
correct_pin = "1234"
pin_verified = False

# 1. PIN verification
for attempt in range(3):
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("Access okay!")
        pin_verified = True
        break
    else:
        chances_left = 2 - attempt

        if chances_left > 0:
            print(f"Wrong PIN! {chances_left} chances left.")
        else:
            print("Your card is blocked 🔒")

# 2. Withdrawal section
if pin_verified:

    another_transaction = "y"

    while another_transaction == "y":

        while True:
            customer_claimed_money = int(
                input("Enter withdrawal amount: ")
            )

            if customer_claimed_money == 0:
                print("Transaction cancelled.")
                break

            elif customer_claimed_money % 500 != 0:
                print("Give multiples of ৳500")

            elif customer_claimed_money > 20000:
                print("Maximum ৳20,000 at a time")

            elif customer_claimed_money > Total_atm_money:
                print("Insufficient balance")

            else:
                # 3. Calculate notes
                notes_1000 = customer_claimed_money // 1000
                remaining_amount = customer_claimed_money % 1000
                notes_500 = remaining_amount // 500

                # 4. Update balance
                Total_atm_money -= customer_claimed_money

                # 5. Print receipt
                print("\n----- ATM RECEIPT -----")
                print(f"Withdrawn amount: ৳{customer_claimed_money}")
                print(f"৳1000 notes: {notes_1000}")
                print(f"৳500 notes: {notes_500}")
                print(f"Remaining balance: ৳{Total_atm_money}")
                print("-----------------------")

                break

        if customer_claimed_money == 0:
            break

        another_transaction = input(
            "Do you want to make another transaction? (y/n): "
        ).lower()

    print("Thank you for using our ATM!")

else:
    print("Access denied.")

