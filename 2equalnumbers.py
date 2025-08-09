def checkifsame(n1, n2):
    if ((n1 ^ n2) != 0):
        print("Both numbers aren't equal")
    else:
        print("Both numbers are equal")

n1 = int(input("Write input 1: "))
n2 = int(input("Write input 2: "))
checkifsame(n1,n2)