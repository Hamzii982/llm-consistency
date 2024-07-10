class Solution:
    def merge(self, S1, S2):
        a = S1
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        i = 0
        print(b)
        d = n + m
        while len(c) < d:
            if i < n:
                c += a[i]
            if i < m:
                c += b[i]
            i += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:07:36 GMT
# Edit distance to buggy_program: 8

# Experiment performed on: 09/07/2024 - 17:49:00 GMT

# Same output for all test cases
