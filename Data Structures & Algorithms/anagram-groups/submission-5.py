class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for string in strs:
            letters = {}
            for char in string:
                if char not in letters:
                    letters[char] = 1
                else:
                    letters[char] += 1

            key = tuple(sorted(letters.items()))

            if key not in anagrams:
                anagrams[key] = [string]
            else:
                anagrams[key].append(string)

        return list(anagrams.values())