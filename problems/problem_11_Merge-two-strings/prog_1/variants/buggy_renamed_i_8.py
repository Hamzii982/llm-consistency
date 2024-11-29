class Solution:

    def merge(self, S1, S2):
        a = S1
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        renamed_i = 0
        d = n + m
        while len(c) < d:
            if renamed_i < n:
                c += a[renamed_i]
                if renamed_i < m:
                    c += b[renamed_i]
            renamed_i += 1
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
# Renamed i to renamed_i
