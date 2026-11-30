numbers = [10,20,30,20,40,10,50,30]
print("Original List:", numbers)
unique_numbers = set(numbers)
print("After Reemoving Duplicate:", unique_numbers)
final_list = list(unique_numbers)
print("Unique List:", final_list)


#common list
students1 = {"Rahul", "Amit", "Rohit", "Neha"}
students2 = {"Amit", "Neha", "Priya", "Karan"}

common = students1.intersection(students2)

print("Common Students:", common)