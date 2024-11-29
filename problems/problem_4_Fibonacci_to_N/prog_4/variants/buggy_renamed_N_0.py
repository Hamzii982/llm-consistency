class Solution:

    def nFibonacci(self, renamed_N):
        arr = [0, 1]
        for i in range(2, renamed_N + 1):
            if arr[i - 1] + arr[i - 2] <= renamed_N:
                arr.append(arr[i - 1] + arr[i - 2])
            else:
                break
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


# Mutations:
# Renamed N to renamed_N
