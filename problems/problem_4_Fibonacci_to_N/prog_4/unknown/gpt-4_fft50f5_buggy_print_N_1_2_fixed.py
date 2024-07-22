class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        i = 2
        while True:
            next_val = arr[i - 1] + arr[i - 2]
            if next_val <= N:
                arr.append(next_val)
                i += 1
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


# Result cached on: 04/03/2024 - 11:33:39 GMT
# Edit distance to buggy_program: 98

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
