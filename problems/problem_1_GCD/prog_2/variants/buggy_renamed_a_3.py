class Solution:
<<<<<<< HEAD:problems/problem_1_GCD/prog_2/variants/buggy_renamed_a_3.py

    def gcd(self, A, B):
        renamed_a = min(A, B)
        for i in range(renamed_a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
=======
    def gcd(self, renamed_A, B):
        a = min(renamed_A, B)
        for i in range(a + 1, 1, -1):
            if renamed_A % i == 0 and B % i == 0:
>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1:problems/problem_1_GCD/prog_2/variants/buggy_renamed_A_0.py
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
# Renamed a to renamed_a
