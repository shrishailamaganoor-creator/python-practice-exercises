#Exercise 3:
"""✅ Problem Statement (Question): Hospital Billing System
A hospital charges its patients based on the following:
•	Room charges per day: ₹2,000
•	Doctor consultation fee (flat): ₹1,500
•	Lab test charges: Based on the number of tests taken. Each test costs ₹300
•	Medicine charges: Total cost of medicines provided
•	Discount: If the total bill (before discount) exceeds ₹10,000, a 10% discount is applied
Write a Python program to calculate the final bill for a patient who:
•	Stayed for 4 days
•	Had 3 lab tests
•	Had medicine charges of ₹2,400"""


days = int(input("Number of days you have stayed: "))

room_charges = days * 2000
consultation_fee = 1500

lab_tests = int(input("Number of lab tests taken: "))
lab_charges = lab_tests * 300

bill = [lab_charges, room_charges, consultation_fee]

total_bill = sum(bill)

discount = total_bill * 10 / 100

if total_bill >= 10000:
    final_bill = total_bill - discount
    print(f"Discount applied. Final bill: {final_bill}")
else:
    print(f"Total bill: {total_bill}")