def insertion_sort_decreasing(arr):
    """
    Sorts an array in monotonically decreasing order using Insertion Sort.

    Args:
        arr: List of comparable elements to be sorted

    Returns:
        The sorted list in decreasing order
    """
    # loop to traverse each element
    for i in range(1, len(arr)):
        key = arr[i]  # Current element to be positioned

        # Move elements of arr
        # to one position ahead of their current position
        j = i - 1
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1

        # Place the key in its correct position
        arr[j + 1] = key

    return arr


# Testing function
def test_insertion_sort_decreasing():
    """Test function with various test cases"""

    # Test case 1: Random integers
    arr1 = [5, 2, 8, 1, 9, 3]
    print(f"Original: {arr1}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr1.copy())}")
    print()

    # Test case 2: Already sorted in decreasing order
    arr2 = [9, 7, 5, 3, 1]
    print(f"Original: {arr2}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr2.copy())}")
    print()

    # Test case 3: Already sorted in increasing order
    arr3 = [1, 3, 5, 7, 9]
    print(f"Original: {arr3}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr3.copy())}")
    print()

    # Test case 4: With duplicates
    arr4 = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    print(f"Original: {arr4}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr4.copy())}")
    print()

    # Test case 5: Single element
    arr5 = [42]
    print(f"Original: {arr5}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr5.copy())}")
    print()

    # Test case 6: Floating point numbers
    arr6 = [3.5, 1.2, 4.8, 2.1, 5.7]
    print(f"Original: {arr6}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr6.copy())}")
    print()

    # Test case 7: Strings (lexicographical order)
    arr7 = ["banana", "apple", "cherry", "date"]
    print(f"Original: {arr7}")
    print(f"Sorted (decreasing): {insertion_sort_decreasing(arr7.copy())}")


# Alternative implementation with detailed step-by-step printing
def insertion_sort_decreasing_with_steps(arr):
    """
    Insertion sort with step-by-step visualization
    """
    print(f"Initial array: {arr}")

    for i in range(1, len(arr)):
        key = arr[i]
        print(f"\nStep {i}: Inserting {key} (index {i})")

        j = i - 1
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
            print(f"  Shifted: {arr}")

        arr[j + 1] = key
        print(f"  Final position: {arr}")

    return arr


if __name__ == "__main__":
    print("=== Basic Insertion Sort (Decreasing Order) ===")
    test_insertion_sort_decreasing()