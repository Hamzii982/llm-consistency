class Solution:
    def merge(self, S1, S2):
        a = len(S1)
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
            print(S1)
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
# Line 30, column 13: inserted print(S1)


# Initial set of fixes:
# Line 13: replace w = a-b with w = a - b
# Line 20: replace w = b-a with w = b - a
# Line 28: replace v = "" with v = ''
# Line 35: replace v = "" with v = ''
# Line 41: replace v = "" with v = ''
# Line 47: replace v = "" with v = ''

# Set of fixes for the mutation:
# Line 17: replace v = "" with v = ''
# Line 19: replace v += j with v = v + j
# Line 23: replace v = "" with v = ''
# Line 25: replace v += j with v = v + j
# Line 29: replace v = "" with v = ''
# Line 31: replace v += j with v = v + j
