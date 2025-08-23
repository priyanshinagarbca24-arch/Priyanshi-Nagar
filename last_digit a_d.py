n = int(input("enter th eno:"))
if n%7==0:
    print("no is divisble by 7.")
else:
    print("no is no divisible by 7.")
l_d = abs(n)%10
if l_d==5:
    print("last digit is 5.")
else:
    print("not ")