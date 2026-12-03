# Assessment 3.7: Sorting Algorithms

**Student Name:** Cristian Abella  
**Algorithm Used:** Bubble Sort

---

## Algorithm for the Sorting Process

1. **Start**
2. **Initialize** a string variable `full_name` with `"Cristian Abella"`.
3. **Create** an empty list called `unsorted_array`.
4. **Convert** `full_name` to uppercase to ensure case-insensitive duplicate checking.
5. **Loop** through each character in `full_name`:
   * **Check** if the character is an alphabet letter (`isalpha()`) to exclude spaces and symbols.
   * **Check** if the letter is not already present in `unsorted_array` to discard duplicates.
   * **Append** the valid, unique letter to `unsorted_array`.
6. **Copy** the contents of `unsorted_array` into a new list called `sorted_array`.
7. **Apply Bubble Sort** to `sorted_array`:
   * Compare each pair of adjacent elements from the start to the end of the unsorted portion.
   * If the left letter comes after the right letter alphabetically (`arr[j] > arr[j + 1]`), swap their positions.
   * Repeat the passes until the entire array is sorted.
8. **Display** both `unsorted_array` and `sorted_array`.
9. **End**

---

## Expected Output
* **Unsorted Array:** `['C', 'R', 'I', 'S', 'T', 'A', 'N', 'B', 'E', 'L']`
* **Sorted Array:** `['A', 'B', 'C', 'E', 'I', 'L', 'N', 'R', 'S', 'T']`
