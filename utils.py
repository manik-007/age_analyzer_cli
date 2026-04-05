# Age Classification Funcation

def classify_age(age):
    if age < 13:
        return "Child"
        # print(f"{name}, is a child \n")
    elif age <= 19:
        return "Teen"
        # print(f"{name}, is a teen \n")
    elif age <= 60:
        return "Adult"
        # print(f"{name}, is an adult \n")
    else:
        return "Senior"
        # print(f"{name}, is a senior \n")

# Category Counter 

def get_category_counts(age_data):
    counts = {
        "Child": 0,
        "Teen": 0,
        "Adult": 0,
        "Senior": 0
    }
    for person in age_data:
        age = person["age"]
        category = classify_age(age)

        if category not in counts:
            counts[category] = 0
            
        counts[category] += 1
    return counts
    
# User Delete function

def delete_user(age_data, name_todelete):
    updated_data = []
    found = False

    for person in age_data:
        if person["name"].lower() == name_todelete.lower():
            found = True # mark as found
            continue # skip -> delete
        updated_data.append(person) #keep others 
    return updated_data, found


# Search by Category Function

def search_by_category(age_data, category):
    results = []

    for person in age_data:
        age = person["age"]
        person_category = classify_age(age)

        if person_category.lower() == category.lower():
            results.append(person)

    return results


# sorting user on the basis of their name and age

def sort_users(age_data, key, order):
    
    # step 1 - decide order
    if order.lower() == "descending":
        reverse = True
    else:
        reverse = False

    # step 2 - decide key
    if key.lower() == "age":
        return sorted(age_data, key = lambda person: person ["age"], reverse = reverse)
    elif key.lower() == "name":
       sorted_list = sorted(age_data, key = lambda person: person ["name"], reverse = reverse)

    else:
        return age_data 
    
    return sorted_list
