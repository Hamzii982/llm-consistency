class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                return 0
        print(S)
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
# Line 8, column 9: inserted print(S)

# Experiment performed on: 22/09/2023 - 17:22:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         print(S)
#         return 1
# 

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
