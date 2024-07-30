class Solution:
    def gcd(self, A, B):
        while B:
            A, B = (B, A % B)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:24:52 GMT
# Edit distance to buggy_program: 93
# Edit distance to manually_written_solution: 19
