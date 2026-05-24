# main.py

from laws import laws

print("===================================")
print(" AI Legal Assistant - Indian Laws ")
print("===================================")

while True:

    user_input = input("\nAsk your legal question: ").lower()

    if user_input == "exit":
        print("Thank you for using AI Legal Assistant")
        break

    found = False

    for keyword in laws:

        if keyword in user_input:
            print("\nAnswer:")
            print(laws[keyword])
            found = True
            break

    if not found:
        print("\nSorry, I don't have information about that law.") 