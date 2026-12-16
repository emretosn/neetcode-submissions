class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l, r = 0, 0
        lret, rret = 0, float("inf")

        tFreq = Counter(t)
        wFreq = defaultdict(int)

        cond = 0

        while r < len(s):
            wFreq[s[r]] += 1

            if s[r] in tFreq and wFreq[s[r]] == tFreq[s[r]]:
                cond += 1

            while cond == len(tFreq):
                if r - l < rret - lret:
                    rret, lret = r, l
                
                wFreq[s[l]] -= 1
                if s[l] in tFreq and wFreq[s[l]] < tFreq[s[l]]:
                    cond -= 1
                l += 1

            r += 1
        
        return s[lret:rret+1] if rret != float("inf") else ""