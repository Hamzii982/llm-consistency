class Solution:
    def gcd(self, A, B):
        print(A)
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 15/07/2024 - 13:56:29 GMT
# Edit distance to buggy_program: 79
# Edit distance to manually_written_solution: 44
