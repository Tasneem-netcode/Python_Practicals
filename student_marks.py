print("Student Marks Management System")
print("Enter student marks in each subject")
sub_1 = float(input("Enter marks for Subject 1: "))
sub_2 = float(input("Enter marks for Subject 2: "))
sub_3 = float(input("Enter marks for Subject 3: "))
sub_4 = float(input("Enter marks for Subject 4: "))
sub_5 = float(input("Enter marks for Subject 5: "))
total = sub_1 + sub_2 + sub_3 + sub_4 + sub_5
average = total /5.0
percentage = (total / 500.0) * 100

if(average >= 80): grade = 'A'
elif(average >= 70 and average < 80): grade = 'B'
elif(average >= 60 and average < 70): grade = 'C'
elif(average >= 50 and average < 60): grade = 'D'
else: grade = 'F'

print("\n--- Student Marks Report ---")

print(f"Total: {total} / 500")
print(f"Average: {average}")
print(f"Percentage: {percentage}")
print(f"Grade: {grade}")