class Solution:
    def merge(self, S1, S2):
        a = ""
        i = 0
        j = 0
        tis = min(len(S1), len(S2))
        for k in range(0, tis):
            a += S1[i]
            a += S2[j]
            print(j)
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


# Result cached on: 15/07/2024 - 11:40:54 GMT

# Experiment performed on: 15/07/2024 - 14:11:04 GMT

# Same output for all test cases
