def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 1. Input Full Name
full_name = "Cristian Abella"

# 2. Exclude symbols/spaces and discard duplicate letters
unsorted_array = []
for char in full_name.upper():
    if char.isalpha() and char not in unsorted_array:
        unsorted_array.append(char)

# 3. Create a copy to sort so both arrays are preserved
sorted_array = unsorted_array.copy()
bubble_sort(sorted_array)

# 4. Display both unsorted and sorted arrays
print("Full Name:", full_name)
print("Unsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)
