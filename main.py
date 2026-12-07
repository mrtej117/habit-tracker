
import json

import os



def add_habit():
    name  = input("Enter Habit name : ")

    habits.append(
        {

        "name": name ,
        "Completed" : False}
        )

    print("Habit added successfully")


    save_habits()


def view_habits():
    if len(habits) == 0:
        print("No Habits added yet")
    else:
        print("Your Habits ")

        for index, habit in enumerate(habits, start=1):
            if habit["Completed"]:
                status = "completed"          
            else:
                status = "pending"
            print(index, ".", habit["name"], "-", status)

def load_habits():
    if os.path.exists("habits.json"):
        with open("habits.json",'r') as file:
            return json.load(file)

    return []



def save_habits():
    with open("habits.json","w") as file:
        json.dump(habits,file,indent=4)


def mark_completed():
    view_habits()

    if len(habits) == 0:
        return
    try:
        number = int(input("Enter a Habit Name to Mark as Completed"))
    except ValueError:
        print("Please enter a valid number!")
        return
    

    if 1 <= number <= len(habits):
        habits[number - 1 ]["Completed"] = True
        save_habits()
        print("Habits Saved Successfully")
    else:
        print("Invalid Habit Number!")

def delete_habit():
    view_habits()
    if len(habits) == 0:
        return 
    try:
        num = int(input("Enter the Habit Number to Delete"))
        
    except ValueError:
        print("Please enter a valid number")
        return

    if 1 <= num <= len(habits):
        deleted = habits.pop(num - 1)
        save_habits()
        print(deleted["name"], "deleted successfully!")

    else:
        print("Invalid Habit Number!")


habits = load_habits()


while True:
    print("\n===== Habit Tracker =====")
    print("1. Add Habit")
    print("2. view Habits")
    print("3. Mark habit completed")
    print("4. Delete Habit")
    print("5. Exit")



    choice = input("choose the option")

    if choice == "1":
        add_habit()

    elif choice =="2":
        view_habits()

    elif choice =="3":
        mark_completed()
    elif choice == "4":
        delete_habit()
    
    elif choice == "5":
        print("Thank you for using Habit Tracker!")
        break

    else:
        print("Invalid Option!")


    

        