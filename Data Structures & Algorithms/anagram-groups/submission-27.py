class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}

        # condense word
        for word in strs:
            temp = 26 * [0]

            for c in word:
                temp[ord(c) - ord("a")] += 1
            
            temp = tuple(temp)
            group = store.get(temp, [])
            group.append(word)
            store[temp] = group
        return list(store.values())