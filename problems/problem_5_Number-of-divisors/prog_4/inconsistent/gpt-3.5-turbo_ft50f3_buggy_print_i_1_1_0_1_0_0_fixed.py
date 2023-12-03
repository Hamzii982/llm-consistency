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
                            if N / i % 3 == 0:
                                count = count + 1
        else:
            return 2
        return count - 1


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 02/12/2023 - 11:20:23 GMT
# Edit distance: 84

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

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
#                             print(i)
#                             count = count + 1
#         else:
#             count = 2
#         return count - 1 if N % 3 == 0 else count
# 
# 
# 
