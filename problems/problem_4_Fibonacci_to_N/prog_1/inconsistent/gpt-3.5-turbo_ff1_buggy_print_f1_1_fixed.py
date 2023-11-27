class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
            if sum >= N:
                break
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


# Result cached on: 25/11/2023 - 22:44:25 GMT
# Edit distance: 69

# Experiment performed on: 27/11/2023 - 19:15:56 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         print(f1)
#         f2 = 1
#         l = [f1, f2]
#         for i in range(2, N + 1):
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
#         return l
# 
# 
# 
