class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] + arr[-2] <= N:
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
            else:
                break
        print(arr)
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


# Result cached on: 07/11/2024 - 20:31:30 GMT

# Experiment performed on: 07/11/2024 - 20:31:30 GMT

# Same output for all test cases
