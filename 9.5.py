def longest_consecutive_subsequence(arr):
    num_set = set(arr)
    longest_streak = 0

    for num in num_set:
        # Check if it's the start of a sequence
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1

            # Count consecutive numbers
            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1

            longest_streak = max(longest_streak, current_streak)

    return longest_streak

# Example usage:
arr1 = [2, 6, 1, 9, 4, 5, 3]
print(longest_consecutive_subsequence(arr1))  # Output: 6

arr2 = [1, 9, 3, 10, 4, 20, 2]
print(longest_consecutive_subsequence(arr2))  # Output: 4

arr3 = [15, 13, 12, 14, 11, 10, 9]
print(longest_consecutive_subsequence(arr3))  # Output: 7