contact_book={}

while True:
    print("\n")
    print("======CONTACT BOOK======")
    print("1.Add Contact")
    print("2. View contact")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")
    
    choice=int(input("Enter a choice:"))
    
    if choice==1:
        user=input("Enter user name:")
        ph_no=input("Enter the phone number:")
        contact_book[user]=ph_no
        print("Contact added successfullyy")
    
    elif choice==2:
        if len(contact_book) == 0:
            print("Add a contact before viewing")
            
        else:
            for user,ph_no in contact_book.items():
                print(user, ":", ph_no)
                
    elif choice==3:
        user=input("Enter the name to be searched:")
        
        if user in contact_book:
            print(user, ":", contact_book[user])
        else:
            print("Contact not found")
            
    elif choice==4:
        user=input("Enter the name to delete:")
        if user in contact_book:
            del contact_book[user]
            print("Contact deleted successfully")
            
        else:
            print("Contact not found")
            
    elif choice==5:
        print("Thank you for using CONTACT BOOK!!")
        break
    
    else:
        print("Invalid choice")