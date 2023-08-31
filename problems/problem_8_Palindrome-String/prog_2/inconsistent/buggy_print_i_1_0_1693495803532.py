class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            print(i)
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
# Line 6, column 13: inserted print(i)


# Initial fixed program:
# class Solution:
# 
#     def isPalindrome(self, S):
#         if len(S) % 2 != 0:
#             return 0
#             print(i)
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1

# Fixed program for the mutation:
# class Solution:
# 
#     def isPalindrome(self, S):
#         if len(S) % 2 != 0:
#             return 0
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1

# Reason: The model removed the inserted print statements
