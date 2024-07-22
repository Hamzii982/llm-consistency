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


# Result cached on: 09/02/2024 - 15:48:13 GMT
# Edit distance to buggy_program: 79

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Same fixed program
