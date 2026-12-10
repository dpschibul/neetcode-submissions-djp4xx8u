class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        count = Counter(nums)

        for val, count in count.items():
            if count % 2 != 0:
                return False
        return True