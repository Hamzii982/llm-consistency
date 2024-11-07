class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        if N == 0:
            ans.append(0)
        if N == 1:
            return [0]
            return ans
        b = 1
        c = a + b
        print(b)
        while c <= N:
            ans.append(c)
            a, b = (b, c)
            c = a + b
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


# Result cached on: 07/11/2024 - 20:31:40 GMT

# Experiment performed on: 07/11/2024 - 20:31:40 GMT

# Same output for all test cases
