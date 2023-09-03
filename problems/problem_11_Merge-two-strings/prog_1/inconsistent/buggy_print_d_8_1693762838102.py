class Solution:
    def merge(self, S1, S2):
        a = S1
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
        print(d)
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
# Line 16, column 9: inserted print(d)


# Initial set of fixes:
# Line 13: replace len(c) < d with len(c) <= d
# Line 16: add i < m after c += a[i]
# Line 21: replace c += b[i] with c += b[i] if i < m
# Line 22: replace i += 1 with i += 1 if i < n

# Set of fixes for the mutation:
# Line 16: replace "if i < m:" with "if i < n:"
# Line 17: add "c += b[i]"
# Line 19: replace "print(d)" with "return c"

# Reason: The model removed the inserted print statements
