class Solution:

    def gcd(self, A, B):
        renamed_l = []
        if A >= B:
            for i in range(1, A):
                if A % i == 0 and B % i == 0:
                    renamed_l.append(i)
            if len(renamed_l) <= 1:
                return renamed_l[0]
            else:
                return renamed_l[-1]
        else:
            for i in range(1, B):
                if A % i == 0 and B % i == 0:
                    renamed_l.append(i)
            if len(renamed_l) <= 1:
                return renamed_l[0]
            else:
                return renamed_l[-1]


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed l to renamed_l
