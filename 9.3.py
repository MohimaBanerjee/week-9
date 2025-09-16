def count_distinct_in_windows(arr, k):
    from collections import defaultdict

    freq = defaultdict(int)
    distinct_count = 0
    result = []

    # Initialize the frequency dictionary for the first window
    for i in range(k):
        if freq[arr[i]] == 0:
            distinct_count += 1
        freq[arr[i]] += 1

    result.append(distinct_count)

    # Slide the window
    for i in range(k, len(arr)):
        # Remove the first element of the previous window
        freq[arr[i - k]] -= 1
        if freq[arr[i - k]] == 0:
            distinct_count -= 1

        # Add the new element of the current window
        if freq[arr[i]] == 0:
            distinct_count += 1
        freq[arr[i]] += 1

        result.append(distinct_count)

    return result

# Example usage:
arr1 = [1, 2, 1, 3, 4, 2, 3]
k1 = 4
print(count_distinct_in_windows(arr1, k1))  # Output: [3, 4, 4, 3]

arr2 = [4, 1, 1]
k2 = 2
print(count_distinct_in_windows(arr2, k2))  # Output: [2, 1]

arr3 = [1, 1, 1, 1, 1]
k3 = 3
print(count_distinct_in_windows(arr3, k3))  # Output: [1, 1, 1]