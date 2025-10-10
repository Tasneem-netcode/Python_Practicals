def get_user_age():
    try:
        age = int(input("Please enter your age: "))
        if age < 0:
            raise ValueError("Age cannot be negative.")
    except ValueError as e:
        print(f"Invalid input: {e}")
    else: 
        print(f"You have entered your age as: {age}")
    finally:
        print("Thank you for using the age input system.")
get_user_age()