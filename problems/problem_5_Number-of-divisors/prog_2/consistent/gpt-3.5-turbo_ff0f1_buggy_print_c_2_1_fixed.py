class Solution:
    def count_divisors(self, n):
        c = 0
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if i != n // i and n // i % 3 == 0:
                    c += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 25/11/2023 - 19:54:38 GMT
# Edit distance: 111

# Experiment performed on: 27/11/2023 - 19:15:56 GMT

# Initial program:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         for i in range(1, int(n**0.5) + 1):
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if i != n // i and n // i % 3 == 0:
#                     c += 1
#         return c
# 
# 
# 

# Reason: The model removed the inserted print statements
