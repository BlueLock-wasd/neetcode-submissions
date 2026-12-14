class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        given_nums = set()
        for x in nums:
            if x in given_nums:
                return True
            given_nums.add(x)
        return False