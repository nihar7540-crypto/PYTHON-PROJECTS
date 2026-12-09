contacts = {}
n = int(input("enter the number of contacts you want to add: "))
for i in range(n):
    details = {}
    name = input("enter name: ")
    phone = int(input("enter phone no.: "))
    email = input("enter email: ")
    details["name"] = name
    details["phone"] = phone
    details["email"] = email  
    contacts[name] = details

print("enter which service do you want")
print("1.add contact")
print("2.search")
print("3.update contact")
print("4.delete")
print("5.show all saved contacts and details")
print("6.exit")

while True:
    
    userinput = int(input("\nenter the no. of service: "))
    
    if userinput == 1:
        name = input("enter name: ")
        phone = int(input("enter phone no.: "))
        email = input("enter email: ")
        new_details = {"name": name, "phone": phone, "email": email}
        contacts[name] = new_details
        print("Added:", contacts[name])
    elif userinput == 2:
        search = input("enter the name you want to search: ")
        if search in contacts:
            print(contacts[search])
        else:
            print("contact not found")
            choice = input("want to add new?? Y/N: ")
            if choice == "Y":
                name = input("enter name: ")
                phone = int(input("enter phone no.: "))
                email = input("enter email: ")
                contacts[name] = {"name": name, "phone": phone, "email": email}
            elif choice == "N":
                continue         
    elif userinput == 3:
        n = input("enter the name in contact whose details you want to update: ")
        if n in contacts:
            choice = input("what do you want to update phone/email: ")
            if choice == "phone":
                phone = int(input("enter phone number to update: "))
                contacts[n]["phone"] = phone
                print("done")
            elif choice == "email":
                email = input("enter email to update: ")
                contacts[n]["email"] = email
                print("done")    
        else:
            print("contact not found")
            choice = input("want to add new?? Y/N: ")
            if choice == "Y":
                name = input("enter name: ")
                phone = int(input("enter phone no.: "))
                email = input("enter email: ")
                contacts[name] = {"name": name, "phone": phone, "email": email}
            elif choice == "N":
                continue    
                
    elif userinput == 4:
        n = input("enter the name in contact whose details you want to delete: ")
        if n in contacts:
            del contacts[n]  
            print(f"Contact '{n}' deleted successfully.")
        else:
            print("contact not found")
            choice = input("want to add new?? Y/N: ")
            if choice == "Y":
                name = input("enter name: ")
                phone = int(input("enter phone no.: "))
                email = input("enter email: ")
                contacts[name] = {"name": name, "phone": phone, "email": email}
            elif choice == "N":
                continue    
                
    elif userinput == 5:
        print(contacts)
        
    elif userinput == 6:
        break  

print("thank you😊")
