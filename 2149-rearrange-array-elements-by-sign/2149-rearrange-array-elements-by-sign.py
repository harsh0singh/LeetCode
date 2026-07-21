class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        arr = [i for i in nums if i>0]
        arr2 = [ i for i in nums if i<0]
        result = []
        while len(result)<len(nums):
            result.append(arr.pop(0))
            result.append(arr2.pop(0))
        return result