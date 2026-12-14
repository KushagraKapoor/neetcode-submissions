class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)  # Dictionary to store list of anagrams
        
        for s in strs:
            # Create a sorted tuple of the string as the key
            sorted_tuple = tuple(sorted(s))
            anagrams[sorted_tuple].append(s)
        
        # Return the values of the dictionary which are the anagram groups
        return list(anagrams.values())
