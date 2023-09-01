class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                print(S)
                return int(1)
        return int(0)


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
# Line 6, column 17: inserted print(S)


# Initial fixed program:
# class Solution:
# 
#     def isPalindrome(self, S):
#         for i in range(0, int(len(S) / 2)):
#             if S[i] != S[len(S) - i - 1]:
#                 print(S)
#                 return int(0)
#         return int(1)

# Fixed program for the mutation:
# class Solution:
# 
#     def isPalindrome(self, S):
#         for i in range(0, int(len(S) / 2)):
#             if S[i] != S[len(S) - i - 1]:
#                 return int(0)
#         return int(1)

# Reason: The model removed the inserted print statements
