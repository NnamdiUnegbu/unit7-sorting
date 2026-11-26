"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # Create a copy so the original list remains unchanged.
    sorted_list = lst.copy()

    # Compare adjacent elements and move larger values to the right.
    for i in range(len(sorted_list)):
        swapped = False

        for j in range(len(sorted_list) - 1 - i):
            if sorted_list[j] > sorted_list[j + 1]:
                # Swap elements that are in the wrong order.
                sorted_list[j], sorted_list[j + 1] = (
                    sorted_list[j + 1], sorted_list[j]
                )
                swapped = True

        # Stop early if no swaps occurred.
        if not swapped:
            break

    return sorted_list



def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # Base case: a list with zero or one element is already sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list into two smaller halves.
    middle = len(lst) // 2
    left_half = lst[:middle]
    right_half = lst[middle:]

    # Recursively sort each half.
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Combine both sorted halves into one sorted list.
    return merge(sorted_left, sorted_right)



def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """

    # Create a new list to store the merged values.
    result = []

    # Track the current position in each list.
    i = 0
    j = 0

    # Compare elements from both lists and select the smaller value.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            # Choose the left value first when equal to maintain stability.
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements from either list.
    result.extend(left[i:])
    result.extend(right[j:])

    # Return the completely merged sorted list.
    return result



def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    # Create an unsorted dataset with at least seven values.
    dataset1 = [45, 12, 89, 23, 67, 5, 34, 18]

    # Display the original dataset.
    print("Original Dataset:", dataset1)

    # Sort the dataset using Bubble Sort.
    bubble_result = bubble_sort(dataset1)
    print("Bubble Sort Result:", bubble_result)

    # Sort the same dataset using Merge Sort.
    merge_result = merge_sort(dataset1)
    print("Merge Sort Result:", merge_result)

    # Confirm that both algorithms produced identical results.
    print("Results Match:", bubble_result == merge_result)


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    # Create a second dataset with different values.
    dataset2 = [100, 75, 25, 90, 10, 60, 40, 15]

    # Display the original dataset.
    print("Original Dataset:", dataset2)

    # Sort using Bubble Sort.
    bubble_result2 = bubble_sort(dataset2)
    print("Bubble Sort Result:", bubble_result2)

    # Sort using Merge Sort.
    merge_result2 = merge_sort(dataset2)
    print("Merge Sort Result:", merge_result2)

    # Compare the results from both algorithms.
    print("Results Match:", bubble_result2 == merge_result2)


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Define different edge cases to test both algorithms.
    edge_cases = [
        ("Empty List", []),
        ("Already Sorted List", [1, 2, 3, 4, 5]),
        ("Duplicate Values", [4, 2, 4, 1, 2]),
        ("Reverse-Sorted List", [5, 4, 3, 2, 1]),
        ("Single Element", [10])
    ]

    # Run both sorting algorithms on every edge case.
    for case_name, test_list in edge_cases:
        print(f"\n{case_name}:")
        print("Original:", test_list)

        bubble_result = bubble_sort(test_list)
        merge_result = merge_sort(test_list)

        print("Bubble Sort:", bubble_result)
        print("Merge Sort:", merge_result)
        print("Results Match:", bubble_result == merge_result)

    # Explain the behavior of the tested edge cases.
    print("\nEDGE CASE EXPLANATIONS:")
    print("1. Empty list: Both algorithms return an empty list.")
    print("2. Sorted list: Both algorithms preserve the existing order.")
    print("3. Duplicate values: Both algorithms retain all duplicate values.")
    print("4. Reverse-sorted list: Both algorithms arrange values in ascending order.")
    print("5. Single element: Both algorithms return the element unchanged.")


if __name__ == "__main__":
    main()