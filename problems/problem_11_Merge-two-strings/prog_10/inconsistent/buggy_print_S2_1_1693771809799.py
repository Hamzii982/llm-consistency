class Solution:
    def merge(self, S1, S2):
        result = ""
        print(S2)
        for i in range(min(len(S1), len(S2))):
            result += S1[i] + S2[i]
        if len(S1) > len(S2):
            result += S1[len(S1) - len(S2) + 1 :]
        elif len(S1) < len(S2):
            result += S2[len(S2) - len(S1) + 1 :]
        return result


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(S2)


# Initial set of fixes:
# Line 10: replace result += S1[i] + S2[i] with result += S1[i] + S2[i] + " "
# Line 12: replace result += S1[len(S1)-len(S2)+1:] with result += S1[len(S2):]
# Line 14: replace result += S2[len(S2)-len(S1)+1:] with result += S2[len(S1):]

# Set of fixes for the mutation:
# Line 4: move print(S2) down to line 5
# Line 11: replace S1[len(S1) - len(S2) + 1 :] with S1[len(S2):]
# Line 13: replace S2[len(S2) - len(S1) + 1 :] with S2[len(S1):]

# Reason: The model removed the inserted print statements
