class Solution:
    def merge(self, S1, S2):
        a = ""
        c = S1 + S2[::-1]
        i = 0
        j = len(c) - 1
        tis = len(min([S1, S2]))
        for k in range(0, tis):
            if i != j:
                print(k)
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
# Line 10, column 17: inserted print(k)


# Initial set of fixes:
# Line 7: replace c = S1 + S2[::-1] with c = S1 + S2
# Line 9: replace tis = len(min([S1, S2])) with tis = min(len(S1), len(S2))
# Line 12: replace for k in range(0, tis): with for k in range(tis):
# Line 13: replace if i != j: with if i < j:
# Line 15: replace a += c[i] with a = a + c[i]
# Line 18: replace a += c[j] with a = a + c[j]
# Line 22: replace a = a + S1[tis:] with a += S1[tis:]
# Line 25: replace a = a + S2[tis:] with a += S2[tis:]

# Set of fixes for the mutation:
# Line 10: add i += 1
# Line 11: add j -= 1
# Line 13: replace len(S1) with len(S2)
# Line 14: replace len(S2) with len(S1)

# Reason: The model removed the inserted print statements
