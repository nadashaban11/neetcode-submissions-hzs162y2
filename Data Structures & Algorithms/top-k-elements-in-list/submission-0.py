class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sortedFreq = sorted(self.frequencyNums(nums).items(), key=lambda x: x[1],reverse=True)
        res = [x[0] for x in sortedFreq[ :k]]
        return res
    def frequencyNums(self, nums: List[int]) -> dict:
        freq = {}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1
        return freq

# time =  O(n logn)
# space = O(n)