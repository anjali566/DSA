# Input -> [2, 3, 4, 5, 6, 7, 8]
# Output -> [8, 2, 3, 4, 5, 6, 7]

def shift_array(nums):
    # Brute force
    # result = [] # O(n)
    # n = len(nums)
    
    # result.append(nums[-1]) # O(1)

    # for index in range(0, n-1): # O(n-1)
    #     result.append(nums[index]) # O(n)

    # return result
    # # Time complexity -> O(n)
    # # Space complexity-> O(n)

    # Optimal approach

    n = len(nums)
    temp_last = nums[-1] # O(1)
    
    for index in range(n-1, -1, -1): # O(n-1)
        nums[index] = nums[index-1]
    nums[0] = temp_last

    return nums

    # Time complexity-> O(n)
    # Space complexity-> O(1)

print(shift_array([2, 3, 4, 5, 6, 7, 8]))