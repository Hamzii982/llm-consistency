class Solution:

    def gcd(self, renamed_A, B):
        if B == 0:
            return renamed_A
        else:
            return self.gcd(renamed_A, B % renamed_A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed A to renamed_A
