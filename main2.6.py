# 6. Find duplicates in three lists
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7]
list3 = [5, 7, 8, 4]

duplicates = []

for num in list1:
    if num in list2 and num in list3:
        duplicates.append(num)

print("Duplicates in all three lists:", duplicates)