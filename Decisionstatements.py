# Python Decision Statements

# 1. Simple If
a = 10
if a > 5:
    print("a is greater than 5")

# 2. If Else
b = 4
if b > 5:
    print("Greater")
else:
    print("Smaller")

# 3. If Elif Else
marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

# 4. Nested If
age = 20
if age >= 18:
    if age >= 20:
        print("Eligible")

# 5. Nested If Else
num = 10
if num > 0:
    if num % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Negative Number")
