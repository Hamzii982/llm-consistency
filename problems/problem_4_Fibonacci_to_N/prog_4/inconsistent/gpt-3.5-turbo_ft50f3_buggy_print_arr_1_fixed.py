class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 2):
            if arr[i - 1] + arr[i - 2] <= N:
                arr.append(arr[i - 1] + arr[i - 2])
            else:
                break
        if N in arr:
            return arr
        else:
            return arr + [N]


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


# Result cached on: 02/12/2023 - 12:01:40 GMT
# Edit distance: 88

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         print(arr)
#         while arr[-1] < N:
#             arr.append(arr[-1] + arr[-2])
#         return arr if N in arr else arr[:-1]
# 
# 
# 
