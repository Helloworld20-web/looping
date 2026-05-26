numput = int(input("Input a number: "))

ognum = numput

lennum = len(str(ognum))

tonum = 0

while numput > 0:
    lennumed = numput % 10
    tonum = tonum + lennumed ** lennum
    numput = numput // 10

if tonum == ognum:
    print(ognum, "is an Armstrong Number")
else:
    print(ognum, "is NOT an Armstrong Number :(")