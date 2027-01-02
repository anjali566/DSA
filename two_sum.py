# input -> [1, 2, 4, 5], 3
# Output -> 1,2

def two_sum(nums, target):
    # Brute Force
    n = len(nums)
    
    for i in range(n-1):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return nums[i], nums[j]

    return -1

    # Time Complexity -> O(n^2)

    # Optimal
    # seen = {}
    # for index, value in enumerate(nums):
    #     compliment = target - value
    #     if compliment in seen:
    #         return compliment, value
    #     else:
    #         seen[value] = index
    
    # return -1

    # Time Complexity-> O(n)
    # Space complexity-> O(n)

print(two_sum([1, 2, 4, 5, 6, 8], 11))
