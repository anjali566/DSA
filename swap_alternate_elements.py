# Input -> [1, 2, 3, 4, 5, 6]
# Output- > [2, 1, 4, 3, 6, 5]

# def swap_adjacent_elements(nums):
#     n = len(nums)
#     left = 0

#     while left <= n-2: # O(N/2)
#         temp = nums[left]
#         nums[left] = nums[left+1]
#         nums[left+1] = temp

#         left += 2

#     return nums

# print(swap_adjacent_elements([1, 2, 3, 4, 5, 6]))
# print(swap_adjacent_elements([1, 2, 3, 4, 5, 6, 7, 8]))

# Q: Follow up-> what if the star index is 1 and not 0
def swap_adjacent_elements(nums):
    n = len(nums)
    left = 1

    while left <= n-2: # O(N/2)
        temp = nums[left]
        nums[left] = nums[left+1]
        nums[left+1] = temp

        left += 2

    return nums

print(swap_adjacent_elements([1, 2, 3, 4, 5, 6]))
print(swap_adjacent_elements([1, 2, 3, 4, 5, 6, 7, 8]))



# Time complexity O(N)
# Space complexity O(1)