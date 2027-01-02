# Input -> [1, 7, 3, 6, 5, 6]
# Output-> 6

def find_piviot(nums):
    # Bruteforce
    # n = len(nums)

    # for i in range(0, n):
    #     left_sum = 0
    #     right_sum = 0

    #     for left in range(i):
    #         left_sum += nums[left]
    #     for right in range(i+1, n):
    #         right_sum += nums[right]

    #     if left_sum == right_sum:
    #         return i
    # return -1

    # Time Complexity -> O(n^2)
    # Space Complexity-> O(1)

    # Optimal prefix sum approach
    # Create the prefix sum array
    # n = len(nums)
    # prefix_sum = []
    # total = 0

    # for num in nums:
    #     prefix_sum.append(total+num)
    #     total += num
    # for index in range(0, n):
    #     left_sum = 0 if index == 0 else prefix_sum[index-1]
    #     right_sum = 0 if index == n-1 else prefix_sum[n-1] - prefix_sum[index] 
    #     if left_sum == right_sum:
    #         return index
    #  return -1

    # Time Complexity-> O(n)
    # Space complexity-> O(n)

    # Can we optimise it further?
    # You don't actually need to store the entire prefix sum array.
    # Prefix sum arrays are useful when you need to query multiple ranges or need previously calculated cumulative sums.
    # But when you only need the current left and right sums while traversing once, a running sum is often more space-efficient.
    n = len(nums)
    total_sum = sum(nums)
    left_sum = 0

    for index in range(0, n):
        right_sum = total_sum - left_sum - nums[index]
        if left_sum == right_sum:
            return index
        left_sum += nums[index]
    
    return -1

# Time Complexity-> O(n)
# Space Complexity-> O(1)

print(find_piviot([1, 7, 3, 6, 5, 6]))
