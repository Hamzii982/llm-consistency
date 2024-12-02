class Solution:
<<<<<<< HEAD

    def gcd(self, renamed_A, B):
        a = min(renamed_A, B)
        for i in range(a + 1, 1, -1):
            if renamed_A % i == 0 and B % i == 0:
=======
    def gcd(self, A, B):
        renamed_a = min(A, B)
        for i in range(renamed_a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed A to renamed_A
