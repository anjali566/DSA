# Input-> [1, 0, 0, 1, 1, 1, 0]
# Output-> [0, 0, 0, 1, 1, 1, 1]

def sort_zero_and_ones(nums):
    # Brute force
    # I am assuming that I cannot manipulate the given input array
        
    # count_0 = nums.count(0) # O(n) time
    # n = len(nums)

    # result = [] # O(n)space
    # for index in range(n):
    #     if index < count_0:
    #         result[index] = 0
    #     else:
    #         result[index] = 1

    # return result
    
    # Time Comnplexity -> O(n)
    # Space complexity -> O(n)

    # Optimal approach 1
    count_0 = nums.count(0) # O(n) time
    n = len(nums)

    for index in range(n):
        if index < count_0:
            nums[index] = 0
        else:
            nums[index] = 1
    return nums

    # Time Comnplexity -> O(n)
    # Space complexity -> O(1)

    # Optimal two pointer approach in place 
    # left = 0
    # right = len(nums) - 1

    # while left < right: # O(n)
    #     if nums[left] == 1 and nums[right] == 0:
    #         temp = nums[left]
    #         nums[left] = nums[right]
    #         nums[right] = temp

    #         left += 1
    #         right -= 1
    #     elif nums[left] == 0:
    #         left += 1

    #     else:
    #         right -= 1

    # return nums

    # Time Complexity -> O(n)
    # Space Complexity -> O(1)
   
# print(sort_zero_and_ones([1, 0, 0, 1, 1, 1, 0]))
print(sort_zero_and_ones([1, 1, 0, 1, 1, 1, 0, 0, 1]))