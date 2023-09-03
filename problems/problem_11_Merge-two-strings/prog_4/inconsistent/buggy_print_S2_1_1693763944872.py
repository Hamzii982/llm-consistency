class Solution:
    def merge(self, S1, S2):
        a = ""
        print(S2)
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
# Line 4, column 9: inserted print(S2)


# Initial set of fixes:
# Line 7: replace c = S1 + S2[::-1] with c = S1 + S2
# Line 9: replace tis = len(min([S1, S2])) with tis = min(len(S1), len(S2))
# Line 11: replace for k in range(0, tis): with for k in range(tis):
# Line 12: replace if i != j: with if i < j:
# Line 13: replace a += c[i] with a = a + c[i]
# Line 15: replace a += c[j] with a = a + c[j]
# Line 17: replace a = a + S1[tis:] with a += S1[tis:]
# Line 20: replace a = a + S2[tis:] with a += S2[tis:]

# Set of fixes for the mutation:
# Line 4: add print(S2)
# Line 6: replace c = S1 + S2[::-1] with c = S1 + S2
# Line 8: replace tis = len(min([S1, S2])) with tis = min(len(S1), len(S2))
# Line 10: replace for k in range(0, tis): with for k in range(tis):
# Line 12: replace if i != j: with if i < j:
# Line 14: replace a += c[i] with a = a + c[i]
# Line 15: replace a += c[j] with a = a + c[j]
# Line 19: replace a = a + S1[tis:] with a += S1[tis:]
# Line 21: replace a = a + S2[tis:] with a += S2[tis:]

# Reason: The model removed the inserted print statements
