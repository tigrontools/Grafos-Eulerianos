import copy

my_list = [10, 20, 30, 40, 50]
list2 = copy.deepcopy(my_list)
removed_item = list2.pop(2)  # Removes element at index 2 (which is 30)
print(my_list)
print(list2)
print(f"Removed item: {removed_item}")
# Output: [10, 20, 40, 50]
# Removed item: 30