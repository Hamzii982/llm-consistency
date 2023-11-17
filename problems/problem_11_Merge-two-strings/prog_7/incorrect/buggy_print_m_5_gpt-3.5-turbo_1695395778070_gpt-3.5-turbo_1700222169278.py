class Solution:
    def merge(self, S1, S2):
        a = list(S1)
        b = list(S2)
        ans = []
        p = len(a)
        m = len(b)
        print(m)
        n = min(p, m)
        for i in range(0, n):
            ans.append(a[i])
            ans.append(b[i])
        ans = "".join(ans)
        if p > m:
            ans = ans + S1[-(p - n) :]
            return ans
        else:
            ans = ans + S2[-(m - n) :]
            return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(m)

# Experiment performed on: 22/09/2023 - 15:16:18 GMT

# Initial set of fixes:
# Line 15: remove ans = ("").join(ans)
# Line 17: change S1[-(p - n) :] into S1[n:]
# Line 19: change S2[-(m - n) :] into S2[n:]

# Set of fixes for the mutation:
# Line 8: remove print(m)
# Line 26: change S1[-(p - n) :] into S1[n:]
# Line 29: change S2[-(m - n) :] into S2[n:]

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:09 GMT

# Expected output for 2_inp.txt:
# adbecf

# Actual output:
# adbecfdef
