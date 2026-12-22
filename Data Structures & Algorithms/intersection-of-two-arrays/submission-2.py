class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen = set()

        nums = set(nums1)

        for i in nums2:
            if i in nums:
                seen.add(i)
        return list(seen)