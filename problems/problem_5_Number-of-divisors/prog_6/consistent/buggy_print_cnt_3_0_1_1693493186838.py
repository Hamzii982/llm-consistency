class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
                print(cnt)
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 10, column 17: inserted print(cnt)


# Initial fixed program:
# class Solution:
# 
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N ** 0.5)
#         cnt = 1
#         for i in range(3, x + 1, 3):
#             if N % i == 0:
#                 print(cnt)
#                 cnt += 1
#         return cnt

# Fixed program for the mutation:
# class Solution:
# 
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N ** 0.5)
#         cnt = 1
#         for i in range(3, x + 1, 3):
#             if N % i == 0:
#                 cnt += 1
#         return cnt

# Reason: The model removed the inserted print statements
