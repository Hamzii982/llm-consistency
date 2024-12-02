class Solution:

    def gcd(self, A, renamed_B):
        while A != 0 and renamed_B != 0:
            if A > renamed_B:
                A = A % renamed_B
            else:
                renamed_B = renamed_B % A
        return renamed_B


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
