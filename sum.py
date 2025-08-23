N = 526 
N = int(input("enter the no:"))
s=0
while(N>0):
    digit = N%10;
    N=N//10
    s+=digit;
print(s)