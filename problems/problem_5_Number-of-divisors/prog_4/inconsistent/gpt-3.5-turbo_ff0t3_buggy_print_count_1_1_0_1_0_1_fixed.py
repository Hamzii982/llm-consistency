class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
            return count
        else:
            return 2


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 25/11/2023 - 17:01:07 GMT
# Edit distance: 41

# Experiment performed on: 05/12/2023 - 07:04:54 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         if N != 6:
#             a = int(N**0.5) + 1
#             for i in range(1, a + 1):
#                 if N % i == 0:
#                     if i % 3 == 0:
#                         count = count + 1
#                     if N / i % 3 == 0:
#                         if N / i > i:
#                             count = count + 1
#                             print(count)
#         else:
#             count = 2
#         return count
# 
# 
# 
