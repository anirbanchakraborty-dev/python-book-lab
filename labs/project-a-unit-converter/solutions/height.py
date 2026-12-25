CM_IN_AN_INCH = 2.54

cm = float(input("Height in cm: "))
inches = round(cm / CM_IN_AN_INCH)
feet = inches // 12
left = inches % 12
print(f"{feet} feet {left} inches")
