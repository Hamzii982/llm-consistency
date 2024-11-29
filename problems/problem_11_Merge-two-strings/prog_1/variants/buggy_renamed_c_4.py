class Solution:

    def merge(self, S1, S2):
        a = S1
        b = S2
        renamed_c = ""
        n = len(a)
        m = len(b)
        i = 0
        d = n + m
        while len(renamed_c) < d:
            if i < n:
                renamed_c += a[i]
                if i < m:
                    renamed_c += b[i]
            i += 1
        return renamed_c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed c to renamed_c
