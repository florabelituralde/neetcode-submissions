class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_list = {}
        # loop in the list
        # sort each
        # if that sorted word is not a key yet in the dictionary, we add it there.
        for i in strs:
            key = "".join(sorted(i))
            if key not in anagram_list:
                anagram_list[key] = []
            anagram_list[key].append(i)

        return list(anagram_list.values())
