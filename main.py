from utils import classify_age, get_category_counts, delete_user, search_by_category, sort_users
from data_manager import load_data, save_data, reset_data

# Load data at the start
age_data = load_data()


while True:
    print("\n--- MENU ---")
    print("========== AGE ANALYZER ========== \n Choose any one from the menu: \n 1. Check Age  \n 2. Show Statistics \n 3. Search by Name \n 4. Exit \n 5. Reset Data \n 6. Delete User \n 7. Search by Category \n 8. Sort \n ==================================\n")

    choice = input("Enter Your choice from the menu: ")

    if choice == "1":
        while True:
            name = input("\nEnter your name: ")
            age_input = input("Enter Your Age: ").strip()

            if not age_input.isdigit():
                print("Please Enter a Number ")
                continue
            age = int(age_input)

            if age < 0 or age > 110:
                print("Please enter a valid age")
                continue
            else:
                age_data.append({"name": name, "age": age})
                save_data(age_data)
                break

        category = classify_age(age)
        print(f"{name} is a {category}")

    elif choice == "2":
        # if len(age_data) == 0: OR
        if not age_data:
            print("No data available. Please add entries first")
        else:
            print("DEBUG:", age_data)
            
            print("---- STATISTICS ----")
            print(f"Total Entries: {len(age_data)}")

            total_age = sum(person["age"] for person in age_data)
            avg = total_age / len(age_data)

            print(f"Average Age: {avg:.2f}")
           
            youngest = min(age_data, key=lambda x: x["age"])
            print(f"Youngest: {youngest['name']} ({youngest['age']})")

            oldest = max(age_data, key=lambda x: x["age"])
            print(f"Oldest: {oldest['name']} ({oldest['age']})") 

            counts = get_category_counts(age_data)
            print(f"Child: {counts['Child']}")
            print("Teen:", counts["Teen"])
            print("Adult:", counts["Adult"])
            print("Senior:", counts["Senior"])
            print("--------------------")

    elif choice == "3":

        search_name = input("Enter name you want to search: ")

        found = False 

        for person in age_data:
            if search_name.lower() in person["name"].lower():
                print(f"Name: {person['name']}")
                print(f"Name: {person['age']}")

                ## Classifying Age
                category = classify_age(person["age"])
                print(f"Category: {category}")

                found =True
                break
        if not found:
                print("No record Found")

    elif choice == "4":
        print("Thankyou For Validating Your Age.....Exiting Program! \n")
        break

    elif choice == "5":
        age_data = reset_data()
        save_data(age_data)
        print("Data has been reset successfully")
        ## data clear here 
    
    elif choice == "6":
        name_todelete = input(f"enter the name which you want to delete: ")
        age_data, found = delete_user(age_data, name_todelete)
        if found:
            save_data(age_data)
            print("User Deleted Successfully")  
        else:
            print("No Record Found")

    elif choice == "7":
        category = input("Enter the Category - Child/Teen/Adult/Senior: ")

        results = search_by_category(age_data, category)

        if not results:
           print("No users found in this category")
        else:
            for person in results:
             print(f"{person["name"]}, ({person["age"]})")

    elif choice == "8":
        key = input("Sort by Age/Name? ")
        order = input("Sort order (asc/desc): ")
        results = sort_users(age_data, key, order)
        print(f"sorted users")
        for person in results:
            print(f"{person['name']} ({person['age']})")

else:
    print("Invalid Choice")
        




