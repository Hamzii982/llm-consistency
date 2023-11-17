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

# Experiment performed on: 19/09/2023 - 18:44:49 GMT

# Initial set of fixes:
# Line 6: change B % A into A % B

# Set of fixes for the mutation:
# Line 4: remove print(A)
# Line 8: change B % A into A % B

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:50 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-3.5-turbo_1695149089141.py", line 16, in <module>
#     print(ob.gcd(A, B))
#           ^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-3.5-turbo_1695149089141.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-3.5-turbo_1695149089141.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_1_GCD/prog_7/inconsistent/buggy_print_A_0_0_gpt-3.5-turbo_1695149089141.py", line 7, in gcd
#     return self.gcd(A, B % A)
#            ^^^^^^^^^^^^^^^^^^
#   [Previous line repeated 996 more times]
# RecursionError: maximum recursion depth exceeded
# 
