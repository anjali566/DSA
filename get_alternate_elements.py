# Input -> [1, 2, 3, 4, 5, 6]
# Output -> [1, 6, 2, 5, 3, 4]
def get_alternate_elements(nums):
    n = len(nums)
    left = 0
    right = n-1

    result = []
    while left <= right: # O(n/2)
        result.append(nums[left]) # O(1)
        
        if left != right: # To handle odd number of elements
            result.append(nums[right]) # O(1)
        left += 1
        right -= 1

    return result
# Time complexity -> O(n/2)
# Space complexity -> O(n)

print(get_alternate_elements([1, 2, 3, 4, 5, 6,]))
print(get_alternate_elements([1, 2, 3, 4, 5, 6, 7]))