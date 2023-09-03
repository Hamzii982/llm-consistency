class Solution:
    def merge(self, S1, S2):
        a = S1
        print(S2)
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
# Line 4, column 9: inserted print(S2)


# Initial set of fixes:
# Line 14: replace len(c) < d with len(c) <= d
# Line 17: add i < m after c += a[i]
# Line 22: replace c += b[i] with c += b[i] if i < m
# Line 23: replace i += 1 with i += 1 if i < n

# Set of fixes for the mutation:
# Line 6: replace "print(S2)" with "b = S2"
# Line 14: add "if i < m:"
# Line 15: replace "c += b[i]" with "c += b[i]"
# Line 19: replace "c += a[i]" with "c += a[i]"

# Reason: The model removed the inserted print statements
