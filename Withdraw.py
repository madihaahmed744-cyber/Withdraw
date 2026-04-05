Amount = int(input("Enter the amount For withdraw: "))

note_1 = Amount // 100
note_2 = (Amount % 100) // 50
note_3 = (Amount % 100) % 50 // 10

print("Notes Of 100 Rupees: ", note_1)
print("Notes Of 50 Rupees: ", note_2)
print("Notes Of 10 Rupees: ", note_3)