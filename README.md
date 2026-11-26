
## Implementation Details

### Bubble Sort

I programmed a version of Bubble Sort. It analyzed two neighboring
elements and exchanged them if they were in the incorrect sequence. To
ensure that I was not changing the initial data, I made a duplicate list.
Further, I included a refinement which would allow me to exit the
algorithm if no exchanges were required.

### Merge Sort

I used a recursive divide and conquer method to sort data.
The program would split up a list of data, recursively sort
both sub-lists and then join them together using the merge
routine.

### Merge Function

I then wrote a function which merged two ordered lists.
Where elements were the same, priority was given to the element on the
left hand list, so that the merged list was stable.

### Testing and Edge Cases

I tested both algorithms using two different datasets
and five edge cases:

1. Empty list.
2. Already sorted list.
3. List containing duplicate values.
4. Reverse-sorted list.
5. Single-element list.

Both algorithms produced identical sorted results
across all tests.

### Performance Analysis

Bubble Sort had a best-case time complexity of O(n)
because of the early stopping optimization. Its
average and worst-case time complexities were O(n²).

Merge Sort maintained O(n log n) time complexity
across its best, average, and worst cases. It required
additional memory for merging.

Merge Sort was more suitable for large datasets,
while Bubble Sort was useful for demonstrating
sorting operations on smaller datasets.

