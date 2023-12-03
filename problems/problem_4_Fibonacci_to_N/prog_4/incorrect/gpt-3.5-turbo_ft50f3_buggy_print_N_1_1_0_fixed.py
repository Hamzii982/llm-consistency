class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] <= N:
            arr.append(arr[-1] + arr[-2])
        return arr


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


# Result cached on: 02/12/2023 - 09:41:42 GMT

# Experiment performed on: 02/12/2023 - 09:45:33 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5
# Actual output:
# 0 1 1 2 3 5 8
