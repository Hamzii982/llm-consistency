def sort_age(lst):
    answer = []
    for i in range(0, len(lst), -1):
        print(answer)
        biggest = lst[i]
        for a in range(i):
            if lst[a][1] > biggest[1]:
                biggest = lst[a]
        answer += biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(answer)
