class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # No valid combination with zero chars
        if len(s1) + len(s2) != len(s3): return False

        dp = set([(-1, -1)])
        for i in range(0, len(s3)):
            new_dp = set()
            for i1, i2 in dp:
                if i1+1 < len(s1) and s1[i1+1] == s3[i]:
                    new_dp.add((i1+1, i2))
                if i2+1 < len(s2) and s2[i2+1] == s3[i]:
                    new_dp.add((i1, i2+1))
            if len(new_dp) == 0: return False
            dp = new_dp
        return len(dp) >= 1
                
