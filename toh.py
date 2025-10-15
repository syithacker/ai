def toh(n,s,d,a):
    if n == 1:
        print("move disk 1 from source ",s,"to destination ",d)
        return
    toh(n-1,s,a,d)
    print("move disk ",n," from source ",s,"to destination ",d)
    toh(n-1,a,d,s)
    print("move disk ",n," from source ",s,"to destination ",d)

n=int(input("enter no of disks:- "))
toh(n,'S','D','A')
