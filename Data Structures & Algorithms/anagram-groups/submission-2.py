class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for i in range(len(strs)):
            key = tuple(self.frequency(strs[i]))
            if key not in res:
                res[key]=[strs[i]]
            else:
                res[key].append(strs[i])
        return list(res.values())


    def frequency(self, s:str):
        freq = [0] * 26
        for i in range(len(s)):
            freq[ord(s[i]) - ord('a')] += 1
        return freq
    


# O(N * M), N is size of strs and M is lenth of word
# O(N * M) -> Space