class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            print(S)
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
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
# Line 4, column 13: inserted print(S)

# Experiment performed on: 19/09/2023 - 15:06:02 GMT

# Initial fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             print(S)
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S)):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 

# Experiment performed on: 17/11/2023 - 12:03:59 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
