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
                    print(a)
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
# Line 15, column 21: inserted print(a)


# Initial set of fixes:
# Line 14: replace len(c) < d with len(c) <= d
# Line 18: add i < m after c += a[i]
# Line 23: replace c += b[i] with c += b[i] if i < m
# Line 24: replace i += 1 with i += 1 if i < n

# Set of fixes for the mutation:
# Line 15: replace "print(a)" with "if i < m: c += b[i]"
# Line 17: replace "print(ob.merge(S1, S2))" with "print(ob.merge(S1, S2))"

# Reason: The model removed the inserted print statements
