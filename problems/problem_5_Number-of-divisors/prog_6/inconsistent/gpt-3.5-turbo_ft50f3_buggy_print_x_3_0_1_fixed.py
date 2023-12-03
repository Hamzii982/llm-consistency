class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
        if N % (x * x) == 0 and x % 3 == 0:
            cnt += 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 01/12/2023 - 22:09:48 GMT
# Edit distance: 46

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(3, x + 1):
#             if N % i == 0 and i % 3 == 0:
#                 cnt += 1
#                 print(x)
#         return cnt + 1 if N % 3 == 0 else cnt
# 
# 
# 
