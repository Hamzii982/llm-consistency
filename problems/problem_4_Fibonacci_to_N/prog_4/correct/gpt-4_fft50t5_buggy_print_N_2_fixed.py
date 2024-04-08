class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] + arr[-2] <= N:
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


# Result cached on: 04/03/2024 - 11:33:15 GMT
# Edit distance: 113

# Experiment performed on: 08/04/2024 - 12:32:30 GMT

# Same output for all test cases
