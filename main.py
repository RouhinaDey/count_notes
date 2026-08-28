amount = int(input("Enter the withdrawal amount: "))

notes_500 = amount // 500
amount = amount % 500

notes_100 = amount // 100
amount = amount % 100

notes_50 = amount // 50
amount = amount % 50

print("500 notes:", notes_500)
print("100 notes:", notes_100)
print("50 notes:", notes_50)
print("Remaining amount:", amount)