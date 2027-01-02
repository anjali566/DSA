# Input -> [1, 1, 4, 8, 8, 9]
# Output-> [1, 4, 8, 9]

def remove_duplicates(nums):
    # BruteForce
    # result = []
    # for num in nums:
    #     if num not in result:
    #         result.append(num)
    
    # return result

    # Time complexity-> O(n^2)
    # Space complexity -> O(n)

    # Optimal -> sorted array

    n = len(nums)
    read = 1
    write = 1

    while read < n:
        if nums[read] != nums[read-1]:
            nums[write] = nums[read]
            write += 1
        read += 1

    return nums[0:write]

    # Time Complexity -> O(n)
    # Space complexity -> O(1) No auxillary space required, except the output

print(remove_duplicates([1, 1, 4, 8, 8, 9]))