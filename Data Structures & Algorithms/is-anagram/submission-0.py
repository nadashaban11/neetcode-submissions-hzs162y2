class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        freqS = self.frequency(s)
        freqT = self.frequency(t)
        for i in range(26):
            if freqS[i] != freqT[i]:
                return False
        return True

    def frequency(self, s:str):
        freq = [0] * 26
        for i in range(len(s)):
            freq[ord(s[i]) - ord('a')] += 1
        return freq
        

# compexity O(N), N is length of s or t
# space O(1) 
