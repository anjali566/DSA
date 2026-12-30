# Input -> [1, 2, 3], [3, 4, 5]
# Output-> [1, 2, 3, 4, 5]-> sorted

def find_union(nums1, nums2):
    # n = len(nums1)
    # m = len(nums2)
    
    # result = set()

    # for num in nums1: # O(n)
    #     result.add(num) # O(1)
    # for num in nums2: # O(m)
    #     result.add(num) # O(1)

    # return list(result) # O(n+m) time and O(n+m) space

    # Time complexity -> O(n+m) + O(n+m)-> O(n+m)
    # Space comnplexity-> O(n+m)

    # Follow up question-> What if both the arrays are already sorted?
    # What if there are duplicates in the array?
    n = len(nums1)
    m = len(nums2)

    i = 0
    j = 0
    result = []
    while i < n and j < m: 
        if nums1[i] < nums2[j]:
            num = nums1[i]
            i += 1
        elif nums1[i] > nums2[j]:
            num = nums2[j]
            j += 1
        else:
            num = nums1[i]
            i += 1
            j += 1

        if not result or result[-1] != num:
            result.append(num)
    
    while i < n:
        if not result or result[-1] != nums1[i]:
            result.append(nums1[i])
        i += 1
   
    while j < m:
        if not result or result[-1] != nums2[j]:
            result.append(nums2[j])
        j += 1
    
    return result

    # Time Complexity-> O(n+m)
    # Space complexity -> O(k) where k is the number of k distinct elements

print(find_union([1, 2, 3, 3, 3], [3, 4, 4, 4, 5]))