class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(2, N + 1):
            sum = f1 + f2
            if sum > N:
                break
            l.append(sum)
            f1 = f2
            f2 = sum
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


# Result cached on: 02/12/2023 - 17:43:02 GMT
# Edit distance: 39

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1, f2]
#         while f2 < N:
#             print(f2)
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
#         return l
# 
# 
# 
