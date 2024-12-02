def sort_age(lst):
    answer = []
    for i in range(0, len(lst), -1):
        biggest = lst[i]
        for renamed_a in range(i):
            if lst[renamed_a][1] > biggest[1]:
                biggest = lst[renamed_a]
        answer += biggest
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed a to renamed_a
