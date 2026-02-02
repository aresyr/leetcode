

def merge(nums1: [int], m: int, nums2: [int], n: int):
    """
    Do not return anything, modify nums1 in-place instead.
    """
    l, i, j = [], 0, 0
    len1 = min(m, len(nums1))
    len2 = min(n, len(nums2))
    if len1 == 0 and len2 == 0:
        # print(l)
        return l
    # print(len1, len2)

    while i < len1 and j < len2:
        if nums1[i] <= nums2[j]:
            l.append(nums1[i])
            i += 1
        else:
            l.append(nums2[j])
            j += 1

    # print(l, i, j)

    if i == len1:
        # print(nums2[j:len2])
        # l.extend(nums2[j:len2])
        for item in nums2[j:len2]:
            # print(item)
            l.append(item)
    if j == len2:
        # l.extend(nums1[i:len1])
        # print(nums1[i:len1])
        for item in nums1[i:len1]:
            # print(item)
            l.append(item)

    # print(l)
    return l


nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3
print("case 1 => ", merge(nums1, m, nums2, n))

nums1 = [1]
m = 1
nums2 = []
n = 0
print("case 2 => ", merge(nums1, m, nums2, n))

nums1 = [0]
m = 0
nums2 = [1]
n = 1
print("case 3 => ", merge(nums1, m, nums2, n))
