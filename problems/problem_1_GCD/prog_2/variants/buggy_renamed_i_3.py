class Solution:

    def gcd(self, A, B):
        a = min(A, B)
        for renamed_i in range(a + 1, 1, -1):
            if A % renamed_i == 0 and B % renamed_i == 0:
                return renamed_i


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
