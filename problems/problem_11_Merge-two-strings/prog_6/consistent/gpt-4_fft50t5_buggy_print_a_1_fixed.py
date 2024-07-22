class Solution:
    def merge(self, S1, S2):
        a = len(S1)
        print(a)
        b = len(S2)
        v = ""
        for i in range(min(a, b)):
            v += S1[i] + S2[i]
        if a > b:
            v += S1[b:]
        elif a < b:
            v += S2[a:]
        return v


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:11:28 GMT
# Edit distance to buggy_program: 585

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Same fixed program
