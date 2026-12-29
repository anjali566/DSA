def search_element(nums, target):
    for index, num in enumerate(nums):
        if num == target:
            return index
    return -1

print(search_element([1, 6, 2, 9, 11], 4))
print(search_element([1, 6, 2, 9, 11], 2))

# Time complexity -> O(n)
# Space comp[elxity -> O(1)
