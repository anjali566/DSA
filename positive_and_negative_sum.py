def get_sum(nums):
    # Initialize two variables for positive and negative sum
    # Iterate throught the array 0 to n-1
    # if num is < 0 then add it to the negative sum else to positive sum
        positive_sum = 0
        negative_sum = 0

        for num in nums:
                if num < 0:
                        negative_sum += num
                else:
                        positive_sum += num

        return (positive_sum, negative_sum)

print(get_sum([-1, 3, 9, -4, 9, 2, -8, 9]))

# Time complexity -> O(n)
# Space complexity -> O(1)