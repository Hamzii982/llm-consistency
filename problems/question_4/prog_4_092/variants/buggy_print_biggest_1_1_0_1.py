def sort_age(lst):
    answer = []
    for i in range(0, len(lst), -1):
        biggest = lst[i]
        for a in range(i):
            if lst[a][1] > biggest[1]:
                biggest = lst[a]
                print(biggest)
        answer += biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(biggest)
