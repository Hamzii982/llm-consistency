def search(x, renamed_seq):
    if max(renamed_seq) < x:
        return len(renamed_seq)
    if x <= min(renamed_seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
