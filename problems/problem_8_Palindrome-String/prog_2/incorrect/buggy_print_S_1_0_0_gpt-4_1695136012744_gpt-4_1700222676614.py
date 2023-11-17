class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                print(S)
                return 0
        return 1


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(S)

# Experiment performed on: 19/09/2023 - 15:06:52 GMT

# Initial fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 12:04:36 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
