class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(2, N):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
        if N > 1:
            l.append(f2)
        else:
            l.append(f1)
        return l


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


# Result cached on: 02/12/2023 - 11:58:26 GMT

# Experiment performed on: 02/12/2023 - 15:28:18 GMT

# Expected output for 1_inp.txt:
# 0 1 1
# Actual output:
# 0 1 0
