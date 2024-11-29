def search(x, seq):
    if seq == () or seq == []:
        return 0
    else:
        for i, renamed_elem in enumerate(seq):
            if x <= renamed_elem:
                return i
            elif x >= seq[len(seq) - 1]:
                return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed elem to renamed_elem
