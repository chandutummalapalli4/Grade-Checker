name = input("Enter Your Name: ")
marks = int(input("Enter your Marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")

else:
    if marks >= 90:
        print("Grade A")
        print("Excellent")

    elif marks >= 70:
        print("Grade B")
        print("Good")

    elif marks >= 60:
        print("Grade C")
        print("Average")

    elif marks >= 50:
        print("Grade D")
        print("Improve")

    else:
        print("Grade F")
        print("Fail")

    # Pass/Fail (only for valid marks)
    if marks >= 50:
        print("Pass")
    else:
        print("Fail")