hours = int(input("Enter study hours: "))

marks = hours * 10

print("Predicted Marks:", marks)

if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail") 