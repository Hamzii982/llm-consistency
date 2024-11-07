class Solution:
    def merge(self, S1, S2):
        a = S1
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        print(m)
        i = 0
        d = n + m
        while len(c) < d:
            if i < n:
                if i < m:
                    c += b[i]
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


# Result cached on: 07/11/2024 - 20:30:44 GMT

# Experiment performed on: 07/11/2024 - 20:30:44 GMT

# Same output for all test cases
