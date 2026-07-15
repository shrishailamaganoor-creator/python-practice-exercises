# Python Practice Exercises

A set of beginner Python exercises covering randomness, string handling, and conditional logic.

---

## Exercise 2: Product of Random Numbers

**Description:** Generates two random numbers (1-10) and asks the user to guess their product. Checks the answer and prints whether it's correct.

**Bonus snippet:** Also includes a small name-greeting script that takes a full name, splits it into first/last, and greets the user by first name only.

```bash
python exercise2.py
```

**Example:**
```
this is your multipication practice questions, multipy these two numbers and enter the product below: 4 , 7
Enter the product of these two number's: 28
your right!it's: 28
```

---

## Exercise 3: Hospital Billing System

**Description:** Calculates a patient's hospital bill based on:
- Room charges: Rs.2,000/day
- Doctor consultation (flat): Rs.1,500
- Lab tests: Rs.300 each
- 10% discount if the bill exceeds Rs.10,000

**Known issue:** Medicine charges are part of the problem statement (Rs.2,400) but are not currently included in the bill calculation - the code only sums lab, room, and consultation charges.

```bash
python exercise3.py
```

**Example (4 days, 3 lab tests):**
```
Number of days you have stayed: 4
Number of lab tests taken: 3
Total bill: 10400
```

---

---

## Exercise 4: Prime Number Checker

**Description:** Takes a number from the user and checks whether it's prime by testing divisibility from 2 up to n-1. Uses a `for...else` loop - the `else` runs only if no `break` occurred (i.e., no divisor was found).

**Known issue:** Doesn't correctly handle edge cases like `0` and negative numbers - since the loop range would be empty, it falls through to the `else` and incorrectly reports them as prime.

```bash
python exercise4.py
```

**Example:**
```
Enter your number: 7
It is a prime
```

---

## Requirements

- Python 3.x

## Author

***
