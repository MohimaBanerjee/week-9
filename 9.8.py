def count_zero_sum_subarrays(arr):
    prefix_sum_freq = {0: 1}
    prefix_sum = 0
    count = 0

    for num in arr:
        prefix_sum += num
        if prefix_sum in prefix_sum_freq:
            count += prefix_sum_freq[prefix_sum]
            prefix_sum_freq[prefix_sum] += 1
        else:
            prefix_sum_freq[prefix_sum] = 1

    return count

# Example usage:
arr1 = [0, 0, 5, 5, 0, 0]
print(count_zero_sum_subarrays(arr1))  # Output: 6

arr2 = [6, -1, -3, 4, -2, 2, 4, 6, -12, -7]
print(count_zero_sum_subarrays(arr2))  # Output: 4

arr3 = [0]
print(count_zero_sum_subarrays(arr3))  # Output: 1