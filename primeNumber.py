for n in range(2,10):
        for x in range(2,n):
            print(x)
            print(n)
        #print ("Start")
            if n%x == 0:
                print (f"{n} is not a prime number")
                break
        else:
            print (f"{n} is a PRIME Number")

print(bool(2==2))