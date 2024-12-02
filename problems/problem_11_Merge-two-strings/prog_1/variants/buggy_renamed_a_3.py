class Solution:

    def merge(self, S1, S2):
        renamed_a = S1
        b = S2
        c = ""
        n = len(renamed_a)
        m = len(b)
        i = 0
        d = n + m
        while len(c) < d:
            if i < n:
                c += renamed_a[i]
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


# Mutations:
# Renamed a to renamed_a
