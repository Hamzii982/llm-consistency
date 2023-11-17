class Solution:
    def nFibonacci(self, N):
        A = []
        if N == 0:
            A.append(0)
        elif N == 1:
            A.append(0)
            A.append(1)
            print(n1)
        else:
            n1 = 0
            n2 = 1
            for i in range(2, N + 1):
                n = n1 + n2
                A.append(n)
                n1 = n2
                n2 = n
        return A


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


# Mutations:
# Line 17, column 13: inserted print(n1)

# Experiment performed on: 22/09/2023 - 17:30:09 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         A = []
#         if N == 0:
#             A.append(0)
#         elif N == 1:
#             A.append(0)
#             A.append(1)
#         else:
#             n1 = 0
#             n2 = 1
#             A.append(n1)
#             A.append(n2)
#             while True:
#                 n = n1 + n2
#                 if n > N:
#                     break
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
#         return A
# 

# Experiment performed on: 17/11/2023 - 12:05:14 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_4_Fibonacci_to_N/prog_6/unknown/buggy_print_n1_2_2_3_gpt-4_1695403809875.py", line 27, in <module>
#     ans = ob.nFibonacci(N)
#           ^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_4_Fibonacci_to_N/prog_6/unknown/buggy_print_n1_2_2_3_gpt-4_1695403809875.py", line 9, in nFibonacci
#     print(n1)
#           ^^
# UnboundLocalError: cannot access local variable 'n1' where it is not associated with a value
# 
