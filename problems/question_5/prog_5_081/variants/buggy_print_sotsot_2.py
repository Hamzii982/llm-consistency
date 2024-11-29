def top_k(lst, k):
    sotsot = []
    while lst:
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot
    print(sotsot)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 5: inserted print(sotsot)
