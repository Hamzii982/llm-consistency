def search(x, seq):
    if seq == []:
        return 0
    else:
        for i, renamed_elem in enumerate(seq):
            if x < renamed_elem:
                return i
            elif x == renamed_elem:
                return i
            elif i == len(seq) - 1:
                return i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed elem to renamed_elem
