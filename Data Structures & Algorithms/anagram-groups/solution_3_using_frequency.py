from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            count = [0] * 26                      # one slot for each of a to z

            for ch in word:
                count[ord(ch) - ord('a')] += 1    # add 1 to that letter's slot

            groups[tuple(count)].append(word)

        return list(groups.values())
