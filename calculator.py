try:
    a = int(input("Enter The  First Number :"))

    b = int( input ("Enter The Second Number :"))
 
    print("What Kind of operation do you want to perfrom. \n press + for addition\n press - for subtraction\n press * multipication\n press / for divison")
 
    o = input("Enter Operation :")
    match o:
        case"+":
            print(f"The Result is:  {a + b} ")
        case"-":
            print(f"The Result is:  {a - b} ")
        case"*":
            print(f"The Result is:  {a * b} ")
        case"/":
            print(f"The Result is:  {a / b} ")
        case default:
            print(f"There was an error")
            
except Exception as e :
    print("Enter a valid value of a and b")