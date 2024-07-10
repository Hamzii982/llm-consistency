class Solution:
    def nFibonacci(self, N):
        arr = [0, 1]
        i = 2
        while True:
            print(i)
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


# Result cached on: 04/03/2024 - 11:33:26 GMT

# Experiment performed on: 10/07/2024 - 14:56:00 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         arr = [0, 1]
#         while arr[-1] + arr[-2] <= N:
#             print(i)
#             arr.append(arr[-1] + arr[-2])
#         return arr
# 
# 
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
