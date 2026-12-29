def get_count(nums):
    # Initialize two count variables for ones and zero's
    # Iterate throught the array 0 to n-1
    # if num is ==  0 then add it to the ones else to zero's count
        ones = 0
        zeros = 0

        for num in nums:
                if num ==  0:
                        zeros += 1
                else:
                        ones += 1

        return (ones, zeros)

print(get_count([0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1]))

# Time complexity -> O(n)
# Space complexity -> O(1)