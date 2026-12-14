class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            if key not in res:
                res[key]=[strs[i]]
            else:
                res[key].append(strs[i])
        return list(res.values())
    


# O(N * M * log(M)), N is size of strs and M is lenth of word
# O(N * M) -> Space