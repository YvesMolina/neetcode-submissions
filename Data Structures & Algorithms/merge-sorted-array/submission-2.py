class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p2 = len(nums2) - 1
        p1 = len(nums1) - p2 - 2
        r = len(nums1) - 1

        for i in range(len(nums1)):
            print(p1, p2)
            if p2 < 0 or p1 > -1 and nums1[p1] >= nums2[p2]:
                nums1[r] = nums1[p1]
                p1 -= 1
            else:
                nums1[r] = nums2[p2]
                p2 -= 1
            r -= 1
