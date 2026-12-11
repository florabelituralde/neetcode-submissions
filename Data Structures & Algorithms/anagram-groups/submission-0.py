class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_list = {} #initialize a dict
        for word in strs: # iterate in strs
            key = "".join(sorted(word)) #sorts the characters of each word and join them back as a string
            if key not in anagram_list: 
                anagram_list[key] = [] #creating a group of words
                anagram_list[key].append(word)
        return list(anagram_list.values())
