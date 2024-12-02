class Solution:

    def merge(self, S1, S2):
        a = list(S1)
        b = list(S2)
        renamed_ans = []
        p = len(a)
        m = len(b)
        n = min(p, m)
        for i in range(0, n):
            renamed_ans.append(a[i])
            renamed_ans.append(b[i])
        renamed_ans = "".join(renamed_ans)
        if p > m:
            renamed_ans = renamed_ans + S1[-(p - n) :]
            return renamed_ans
        else:
            renamed_ans = renamed_ans + S2[-(m - n) :]
            return renamed_ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed ans to renamed_ans
