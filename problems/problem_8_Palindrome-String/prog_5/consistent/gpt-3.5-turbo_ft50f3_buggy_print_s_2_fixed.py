class Solution:
    def isPalindrome(self, S):
        return check(S, 0, len(S) - 1)


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 02/12/2023 - 11:49:25 GMT
# Edit distance: 140

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         return check(S, 0, len(S) - 1)
# 
# 
# 

# Reason: The model removed the inserted print statements
