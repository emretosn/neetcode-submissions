class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start, end = 0, 0
        window = defaultdict(int)
        ret = 0

        while end < len(s):
            window[s[end]] += 1
            highest = max(window.values())
            if end - start + 1 - highest > k:
                window[s[start]] -= 1
                start += 1
            ret = max(ret, end-start+1)
            end += 1

        return ret