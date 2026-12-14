from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dic = defaultdict(list)

        for s in strs:
            word_keeper = {}
            for i in s:
                word_keeper[i] = word_keeper.get(i, 0) + 1

            key = tuple(sorted(word_keeper.items()))
            word_dic[key].append(s)

        return list(word_dic.values())