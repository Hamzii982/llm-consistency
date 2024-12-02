def search(x, renamed_seq):
    if renamed_seq == () or renamed_seq == []:
        return 0
    else:
        for i, elem in enumerate(renamed_seq):
            if x <= elem:
                return i
            elif x >= renamed_seq[len(renamed_seq) - 1]:
                return len(renamed_seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
