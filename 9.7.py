def find_zero_sum_pairs(arr):
    arr.sort()  # Sort the array first
    seen = set()
    result = []

    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == 0:
            pair = [arr[left], arr[right]]
            if tuple(pair) not in seen:
                seen.add(tuple(pair))
                result.append(pair)
            left += 1
            right -= 1
        elif current_sum < 0:
            left += 1
        else:
            right -= 1

    return result

# Example usage:
arr1 = [-1, 0, 1, 2, -1, -4]
print(find_zero_sum_pairs(arr1))  # Output: [[-1, 1]]

arr2 = [6, 1, 8, 0, 4, -9, -1, -10, -6, -5]
print(find_zero_sum_pairs(arr2))  # Output: [[-6, 6], [-1, 1]]