class Solution:
    def merge(self, S1, S2):
        a = S1
        print(a)
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        i = 0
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


# Mutations:
# Line 4, column 9: inserted print(a)


# Initial set of fixes:
# Line 11: replace len(c) < d with len(c) <= d
# Line 14: add i < m after c += a[i]
# Line 17: replace c += b[i] with c += b[i] if i < m
# Line 18: replace i += 1 with i += 1 if i < n

# Set of fixes for the mutation:
# Line 9: replace "if i < m:" with "if i < n:"
# Line 10: add "c += b[i]"
# Line 12: replace "d = n + m" with "d = n + m - 1"

# Reason: The model removed the inserted print statements
