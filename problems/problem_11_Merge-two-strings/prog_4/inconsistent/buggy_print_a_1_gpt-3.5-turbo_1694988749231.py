class Solution:
    def merge(self, S1, S2):
        a = ""
        print(a)
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                a += c[i]
                a += c[j]
            i += 1
            j -= 1
        if len(S1) > len(S2):
            a = a + S1[tis:]
        else:
            a = a + S2[tis:]
        return a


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

# Experiment performed on: 17/09/2023 - 22:12:29 GMT

# Initial set of fixes:
# Line 9: replace "range(0, tis)" with "range(tis)"
# Line 15: replace "a += c[i]" with "a = a + c[i]"

# Set of fixes for the mutation:
# Line 11: replace "a += c[i]" with "a = a + c[i]"
# Line 4: add "print(a)"

# Reason: The model removed the inserted print statements
