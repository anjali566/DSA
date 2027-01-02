# Input -> [2, 4, 6, 8, 7, 6, 8]
# Output-> 6

def first_repeating_element(nums):
    # n = len(nums)

    # for i in range(0, n-1):
    #     for j in range(i+1, n):
    #         if nums[i] == nums[j]:
    #             return nums[i]

    # return -1

    # Time Complexity -> O(n^2)
    # Space Complexity -> O(1)

    # Optimal
    frequency = {}
    
    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1
    
    for num, freq in frequency.items():
        if freq > 1:
            return num
    
    return -1
    # Time complexity -> O(n)
    # Space complexity -> O(n)

print(first_repeating_element([2, 4, 6, 8, 7, 6, 8]))
