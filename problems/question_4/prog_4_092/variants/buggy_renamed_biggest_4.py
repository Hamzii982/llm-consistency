def sort_age(lst):
    answer = []
    for i in range(0, len(lst), -1):
<<<<<<< HEAD
        renamed_biggest = lst[i]
        for a in range(i):
            if lst[a][1] > renamed_biggest[1]:
                renamed_biggest = lst[a]
        answer += renamed_biggest
=======
        biggest = lst[i]
        for a in range(i):
            if lst[a][1] > biggest[1]:
                renamed_biggest = lst[a]
        answer += biggest
>>>>>>> 9df70d79b38465f133bf1918ee292a77e16740a1
    return answer


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed biggest to renamed_biggest
