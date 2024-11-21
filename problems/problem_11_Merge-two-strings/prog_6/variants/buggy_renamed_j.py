class Solution:

    def merge(self, S1, S2):
        a = len(S1)
        b = len(S2)
        if a > b:
            v = ""
            w = a - b
            r = S1[:b]
            t = S2
            d = [(i, renamed_j) for i, renamed_j in zip(r, t)]
            for i in d:
                for renamed_j in i:
                    v += renamed_j
            return v + S1[-w:]
        elif a < b:
            v = ""
            w = b - a
            r = S2[:a]
            t = S1
            d = [(i, renamed_j) for i, renamed_j in zip(r, t)]
            for i in d:
                for renamed_j in i:
                    v += renamed_j
            return v + S2[-w:]
        else:
            v = ""
            r = S1[:b]
            t = S2
            d = [(i, renamed_j) for i, renamed_j in zip(r, t)]
            for i in d:
                for renamed_j in i:
                    v += renamed_j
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
# Renamed j to renamed_j
