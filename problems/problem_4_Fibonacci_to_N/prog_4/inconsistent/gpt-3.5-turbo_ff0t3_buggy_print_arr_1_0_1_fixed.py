class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        for i in range(2, N + 1):
            if arr[i - 1] + arr[i - 2] <= N:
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


# Result cached on: 26/11/2023 - 07:00:07 GMT
# Edit distance: 27

# Experiment performed on: 04/12/2023 - 21:01:12 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         for i in range(2, N + 1):
#             if arr[i - 1] + arr[i - 2] <= N:
#                 arr.append(arr[i - 1] + arr[i - 2])
#                 print(arr)
#             else:
#                 break
#         return arr if N in arr else arr[:-1]
# 
# 
# 
