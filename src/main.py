import openai

openai.api_key_path = 'api_key'


def main():
    answer = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'user',
             'content': """I’m working on a Python programming problem. The current program below is not working well.
              Can you help in fixing this program with as few changes as possible? Do not refactor the code. Below I first provide the problem description and then the current buggy program.

              Given two positive integers A and B, return GCD of A and B. Assume that 1 ≤ A and B ≤ 10^9. The expected time complexity is O(log(min(A, B))), the expected auxiliary space is O(1).

              Buggy Program:
              #User function Template for python3

              class Solution:               #1
                  def gcd(self, A, B):      #2
                      # code here           #3
                      print(A)              #4
                      while (A%B!=0):       #5
                          A,B=B,A%B         #6
                          return B          #7

              #{ Driver Code Starts
              #Initial Template for Python 3

              if __name__ == '__main__':
                  t = int(input())
                  for _ in range(t):
                    A,B = list(map(int, input().strip().split()))
                    ob = Solution()
                  print(ob.gcd(A,B))
              # } Driver Code Ends

              Can you fix the above buggy program? The code marked as #Driver Code is correct and should not be be modified. The line numbers start at 1, they are given as a comment at the end of each modifiable line of code.  Make sure that you make minimal possible changes needed to fix the program and that you do not refactor the code.

              Provide the fixed program, do not comment, do not explain."""}
        ],
        temperature=0
    )
    fixed_program = answer['choices'][0]['message']['content']
    print(fixed_program)


if __name__ == '__main__':
    main()
