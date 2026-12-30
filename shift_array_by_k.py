# Input-> array and right shift value

def shift_array_by_k(nums, k):
    # n = len(nums)
    # if k > n:
    #     k = k % n

    # temp = nums[n-k: n] # O(k) space and time
    # print(temp)

    # for index in range(n-1, k-1, -1): # O(n)
    #     nums[index] = nums[index-k]
    #     print(nums)

    # index = k-1
    # while index > -1: # O(k)
    #     nums[index] = temp[index]
    #     index -= 1
    #     print(nums)

    # return nums

    # time complexity-> O(n)
    # Space complexity-> O(k)

    # Optimal approach
    n = len(nums)
    if k > n:
        k = k % n
    def reverse(left, right):
        while left < right:
                temp = nums[left]
                nums[left] = nums[right]
                nums[right] = temp
        
                left += 1
                right -= 1
   
    # reverse thew whole array
    reverse(0, n-1)
    
    # Reverse the first k-1 elements
    reverse(0, k-1)

    # reverse the k to n-1 elements
    reverse(k, n-1)
    print(nums)

print(shift_array_by_k([1, 2, 3, 4, 5, 6], 9))