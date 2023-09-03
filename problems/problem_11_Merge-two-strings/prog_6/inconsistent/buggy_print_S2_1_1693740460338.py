class Solution:
    def merge(self, S1, S2):
        a = len(S1)
        print(S2)
        b = len(S2)
        if a > b:
            v = ""
            w = a - b
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S1[-w:]
        elif a < b:
            v = ""
            w = b - a
            r = S2[:a]
            t = S1
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S2[-w:]
        else:
            v = ""
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v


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
# Line 12: replace w = a-b with w = a - b
# Line 20: replace w = b-a with w = b - a
# Line 28: replace v = "" with v = ''
# Line 34: replace v = "" with v = ''
# Line 40: replace v = "" with v = ''
# Line 46: replace v = "" with v = ''

# Set of fixes for the mutation:
# Line 4: add print(S2)
# Line 9: replace v = "" with v = ''
# Line 14: replace v = "" with v = ''
# Line 19: replace v = "" with v = ''
# Line 24: replace v = "" with v = ''

# Reason: The model removed the inserted print statements
