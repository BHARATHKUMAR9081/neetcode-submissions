class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            freq=[0]*26
            for char in s:
                freq[ord(char)-ord('a')]+=1
            dic[str(freq)].append(s)
        return list(dic.values())