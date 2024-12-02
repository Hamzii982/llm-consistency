class Solution:

    def merge(self, renamed_S1, S2):
        a = len(renamed_S1)
        b = len(S2)
        if a > b:
            v = ""
            w = a - b
            r = renamed_S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + renamed_S1[-w:]
        elif a < b:
            v = ""
            w = b - a
            r = S2[:a]
            t = renamed_S1
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S2[-w:]
        else:
            v = ""
            r = renamed_S1[:b]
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
# Renamed S1 to renamed_S1
