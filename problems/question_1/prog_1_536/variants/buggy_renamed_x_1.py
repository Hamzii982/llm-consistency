def search(renamed_x, seq):
    if max(seq) < renamed_x:
        return len(seq)
    if renamed_x <= min(seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
