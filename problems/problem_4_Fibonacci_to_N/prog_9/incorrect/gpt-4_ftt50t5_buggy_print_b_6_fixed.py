class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        if N == 0:
            return [0]
        if N == 1:
            return ans
        a = 1
        b = 1
        c = a + b
        while c <= N:
            ans.append(c)
            a, b = (b, c)
            c = a + b
        if N == b and ans[-1] != b:
            ans.append(b)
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


# Result cached on: 15/07/2024 - 14:00:55 GMT

# Experiment performed on: 15/07/2024 - 14:14:48 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5
# Actual output:
# 0 1 2 3 5
