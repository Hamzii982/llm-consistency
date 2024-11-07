class Solution:
    def merge(self, S1, S2):
        a = ""
        print(S2)
        i = 0
        j = 0
        tis = len(min([S1, S2]))
        while i < len(S1) and j < len(S2):
            if i != j:
                a += S1[i]
                a += S2[j]
            i += 1
            j += 1
        if len(S1) > len(S2):
            a = a + S1[tis:]
        else:
            a = a + S2[tis:]
        return a


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:51 GMT

# Experiment performed on: 07/11/2024 - 20:31:51 GMT

# Same output for all test cases
