number=input ("please Emter numbers")
if number.isdigit() :
    print(number)
else:
    num=number.split("+")
    num.sort()
    print("+".join(num))


