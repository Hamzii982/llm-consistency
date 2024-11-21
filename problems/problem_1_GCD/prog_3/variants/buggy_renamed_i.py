class Solution:

    def gcd(self, A, B):
        l = []
        if A >= B:
            for renamed_i in range(1, A):
                if A % renamed_i == 0 and B % renamed_i == 0:
                    l.append(renamed_i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]
        else:
            for renamed_i in range(1, B):
                if A % renamed_i == 0 and B % renamed_i == 0:
                    l.append(renamed_i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
