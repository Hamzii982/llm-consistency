class Solution:

    def merge(self, S1, S2):
        a = len(S1)
        b = len(S2)
        if a > b:
            renamed_v = ""
            w = a - b
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    renamed_v += j
            return renamed_v + S1[-w:]
        elif a < b:
            renamed_v = ""
            w = b - a
            r = S2[:a]
            t = S1
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    renamed_v += j
            return renamed_v + S2[-w:]
        else:
            renamed_v = ""
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    renamed_v += j
            return renamed_v


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Renamed v to renamed_v
