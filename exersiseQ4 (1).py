n = int(input("Enter your number:"))    
if n==1:
    print("1 is nerther a prime nor a complaste")
else:
            for i in range (2,n):
                if n%i == 0:
                    print("It isn't a prime number")
                    break
            else:
                print("It is a prime")
     
     