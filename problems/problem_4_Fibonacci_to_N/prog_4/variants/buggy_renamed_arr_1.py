class Solution:

    def nFibonacci(self, N):
        renamed_arr = [0, 1]
        for i in range(2, N + 1):
            if renamed_arr[i - 1] + renamed_arr[i - 2] <= N:
                renamed_arr.append(renamed_arr[i - 1] + renamed_arr[i - 2])
            else:
                break
        return renamed_arr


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
# Renamed arr to renamed_arr
