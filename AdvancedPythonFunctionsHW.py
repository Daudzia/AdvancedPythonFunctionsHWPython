numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
filtered_numbers = [num for num in numbers if num % 2 != 0]
print(filtered_numbers)

names = ["Ali", "Daud", "Saad", "Daud", "Hadi"]
cleaned_names = [name for name in names if name != "Daud"]
print(cleaned_names)
