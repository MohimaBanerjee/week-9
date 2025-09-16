def find_duplicates(arr):
    duplicates = []
    for i in range(len(arr)):
        index = abs(arr[i]) - 1  # since elements are from 1 to n
        if arr[index] < 0:
            duplicates.append(index + 1)
        else:
            arr[index] = -arr[index]
    return duplicates

# Example usage:
arr1 = [2, 3, 1, 2, 3]
print(sorted(find_duplicates(arr1)))  # Output: [2, 3]

arr2 = [3, 1, 2]
print(sorted(find_duplicates(arr2)))  # Output: []