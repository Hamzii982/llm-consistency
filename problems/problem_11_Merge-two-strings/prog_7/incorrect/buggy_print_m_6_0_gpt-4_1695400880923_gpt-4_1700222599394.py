class Solution:
    def merge(self, S1, S2):
        a = list(S1)
        b = list(S2)
        ans = []
        p = len(a)
        m = len(b)
        n = min(p, m)
        for i in range(0, n):
            print(m)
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
# Line 10, column 13: inserted print(m)

# Experiment performed on: 22/09/2023 - 16:41:20 GMT

# Initial set of fixes:
# Line 16: replace "ans = ans + S1[-(p - n) :]" with "ans = ans + S1[n:]"
# Line 19: replace "ans = ans + S2[-(m - n) :]" with "ans = ans + S2[n:]"

# Set of fixes for the mutation:
# Line 16: change "S1[-(p - n) :]" into "S1[n:]"
# Line 19: change "S2[-(m - n) :]" into "S2[n:]"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:19 GMT

# Expected output for 2_inp.txt:
# adbecf

# Actual output:
# adbecfdef
