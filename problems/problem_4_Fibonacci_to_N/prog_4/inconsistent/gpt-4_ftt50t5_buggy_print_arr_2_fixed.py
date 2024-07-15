class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        while arr[-1] + arr[-2] <= N:
            arr.append(arr[-1] + arr[-2])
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


# Result cached on: 15/07/2024 - 14:09:47 GMT

# Experiment performed on: 15/07/2024 - 14:15:12 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] + arr[-2] <= N:
#             arr.append(arr[-1] + arr[-2])
#         return arr
# 
# 
#         print(arr)
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         N = int(input())
#         ob = Solution()
#         ans = ob.nFibonacci(N)
#         for i in ans:
#             print(i, end=" ")
#         print()
# # Driver Code Ends
# 
