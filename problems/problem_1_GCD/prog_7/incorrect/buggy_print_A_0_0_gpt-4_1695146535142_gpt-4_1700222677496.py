class Solution:
    def gcd(self, A, B):
        if B == 0:
            print(A)
            return A
        else:
            return self.gcd(A, B % A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 4, column 13: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:02:15 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             print(A)
#             return B
#         else:
#             return self.gcd(B % A, A)
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if B == 0:
#             print(A)
#             return A
#         else:
#             return self.gcd(B, A % B)
# 

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-4_1695146535142.py", line 16, in <module>
#     print(ob.gcd(A, B))
#           ^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-4_1695146535142.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-4_1695146535142.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-4_1695146535142.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   [Previous line repeated 996 more times]
# RecursionError: maximum recursion depth exceeded
# 
