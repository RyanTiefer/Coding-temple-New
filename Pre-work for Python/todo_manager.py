print("=" * 40)
print("My To-Do List")
print("=" * 40)

# To-do list tasking
todo_list = ["Buy Groceries", "Finish homework", "Call the dentist"]

# Display to-do list in order
for i in range(len(todo_list)):
    print(f"{i + 1}. {todo_list[i]}")
print(f"\nTotal tasks: {len(todo_list)}")

# Adding option for user
print("\n What would you like to do?")
print("1. Add a task")
print("2. Remove a task")
option = input(f"\nChoice: ")

if option == "1":
    # Adds a task at end of list
    new_task = input("Enter new task: ")
    todo_list.append(new_task)
    # Print updated list
    print("\nUpdated list: ")
    for i in range(len(todo_list)):
        print(f"{i + 1}. {todo_list[i]}")
    print(f"\nTotal tasks: {len(todo_list)}")
    # Removal option for tasks
elif option == "2":
    try:
        number = int(input("Enter a task to remove: "))
        # We reject 0 because no error occurs when pop is read.
        if number < 1:
            raise IndexError
        removed = todo_list.pop(number - 1)
        print(f"\nRemoved: {removed}")

        print("\nUpdated list: ")
        for i in range(len(todo_list)):
            print(f"{i + 1}. {todo_list[i]}")
        print(f"\nTotal tasks: {len(todo_list)}")

    except ValueError:
        # Stops user from typing letters or nothing instead of numbers.
        print("Error! Please enter a number!")
    except IndexError:
        # Number was not in list
        print("Error! That number doesn't exist in the task list!")

else:
    print("Error! Not a choice!")
