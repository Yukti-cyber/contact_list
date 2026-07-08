def add_contact():
    name = input(" enter name please to add: ").capitalize()
    while True:
        number = (input(" enter phone no.: "))
        
        if len(number) == 10:
                    if number.isdigit():
                        print(f' contact added succesfully \n Name: {name}')
                        print(f' Phone no.: {number}')
                        with open("contact.txt","a") as file:
                            file.write(f"{name},{number}\n")
                        print("Contact Saved Successfully!")
                        break
        else:
                    print("sry invalid phone no. , Write it properly: ")
    
        

def view_contact():
    print("contact list =>")
    with open("contact.txt","r") as file:
        data = file.read()
    print(data)
    
def search_contact():
    user_search = input("Enter name you want to search: ").capitalize()
    found =False
    with open("contact.txt", "r") as file:
        for line in file:
            saved_name , number = line.split(",")
            
            if user_search== saved_name:
                print("\n Contact Found!")
                print(f'Name: {saved_name}')
                print(f' Phone no.: {number}')
                found = True
    if found == False:
                print("no match")   

                
def delete_contact():
    dlt_contact = input("enter name you want to delete: ").capitalize()
    contacts=[]
    found = False
    with open("contact.txt","r") as file:
        for line in file:
            saved_name , number= line.strip().split(",")
            if saved_name == dlt_contact:
                found = True
                print(f'{saved_name}, deleted successfully')
            else:
                contacts.append(line)
    with open("contact.txt" ,"w") as file:
        for contact in contacts:
            file.write(contact)
    if found == False:
        print("Contact not found")


def exit_program():
    print(" thank you for visitng :)")
def menu():
    while True:
        print("="*9 ," CONTACT BOOK", "="*9)
        print(" 1. Add Contact\n 2. View Contact\n 3. Search Contact\n 4. Delete Contact\n 5. Exit")
        choice = input(" Enter What You Want: ")
        if choice == "1" :
            add_contact()
        elif choice =="2" :
            view_contact()
        elif choice =="3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            exit_program()
            break
        else:
            print(" INVALID number")
            break
            

menu()

    
