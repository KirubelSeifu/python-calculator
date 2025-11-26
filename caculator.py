def add(n1,n2):
    return n1 + n2;

def sub(n1,n2):
    return n1 - n2;

def mul(n1,n2):
    return n1 * n2;

def div(n1, n2):
    if n2 == 0:
        return "Error: Cannot divide by zero" 
    else: 
        return n1 / n2
def main():     
  while True:
  
    print (" your choice (1-5)")
    print("1. addition")
    print("2. substraction")
    print("3. multiplication")
    print("4. division")
    print("5. exit")
    
    try:
        choice = int(input("enter your choice: "))

        if choice == 5:
            print ("Good Bye!")
            break
        
        if choice < 1 or choice >5:
            print("Invalid Input please choose 1-5 ")  
            continue
        
        n1 = int(input("enter your 1st number: "))
        n2 = int(input("enter your 2nd number: "))

        if choice == 1: 
            result = add(n1,n2) 
            print(f"{n1} + {n2} = {result}")
        elif choice == 2:
            result = sub(n1,n2) 
            print(f"{n1} - {n2} = {result}")
        elif choice == 3:
            result = mul(n1,n2)  
            print(f"{n1} * {n2} = {result}")
        elif choice == 4:
            result = div(n1,n2)  
            print(f"{n1} / {n2} = {result}")
    except ValueError:
        print("Invalid Input! please enter numbers only")
        
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()