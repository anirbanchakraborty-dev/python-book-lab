CM_IN_AN_INCH = 2.54

cm = float(input("Height in cm: "))
inches = cm / CM_IN_AN_INCH
feet = inches // 12
left = inches % 12
print(f"{feet:.0f} feet {left:.0f} inches")
