class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        else:
            print(A)
            return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 15/07/2024 - 12:12:38 GMT
# Edit distance to buggy_program: 7

# Experiment performed on: 27/07/2024 - 08:13:57 GMT

# Same fixed program
