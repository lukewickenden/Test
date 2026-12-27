class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)

        for i in strs:
            count = [0] * 26
            for j in strs:
                count[ord(j) - ord("a")] += 1
            seen[tuple(count)].append(s)
        return list(seen.values) 