# Input -> [10, 11, 12, 13, 14, 15]
# Output -> [15, 14, 13, 12, 11, 10]

def reverse_array(nums):
    
    # Bruteforce
    # n = len(nums)
    # result = [] # O(n)
    # for index in range(n-1, -1, -1): # O(n)
    #     result.append(nums[index]) # O(1)

    # return result
# Time complexity-> O(n)
# Space complexity-> O(n)

    # Optimised two pointers approach
    n = len(nums)
    left = 0
    right = n-1

    while left < right: # O(N)
        temp = nums[left]
        nums[left] = nums[right]
        nums[right] = temp

        left += 1
        right -= 1

    return nums

print(reverse_array([10, 11, 12, 13, 14, 15]))
# We perform n/2 swaps. In each swap 2 elemenst are involved. We ignore trhe constant factor, hence O(n) is the time complexity.
# Space complexity -> O(1)
