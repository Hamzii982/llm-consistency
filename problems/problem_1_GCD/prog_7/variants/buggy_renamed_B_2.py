class Solution:

    def gcd(self, A, renamed_B):
        if renamed_B == 0:
            return A
        else:
            return self.gcd(A, renamed_B % A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed B to renamed_B
