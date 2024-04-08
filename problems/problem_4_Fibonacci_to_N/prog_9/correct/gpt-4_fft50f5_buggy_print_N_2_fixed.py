class Solution:
    def nFibonacci(self, N):
        ans = [0]
        if N == 0:
            return ans
        a = 0
        b = 1
        while b <= N:
            ans.append(b)
            a, b = (b, a + b)
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        ans = ob.nFibonacci(N)
        for i in ans:
            print(i, end=" ")
        print()
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:30:10 GMT
# Edit distance: 164

# Experiment performed on: 08/04/2024 - 12:23:09 GMT

# Same output for all test cases
