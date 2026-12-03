class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for str in strs:
            letters = {}
            for char in str:
                if not char in letters:
                    letters[char] = 1
                else:
                    letters[char] += 1

            key = tuple(sorted(letters.items()))

            if not key in groups:
                groups[key] = [str]
            else:
                groups[key].append(str)
        return list(groups.values())
        