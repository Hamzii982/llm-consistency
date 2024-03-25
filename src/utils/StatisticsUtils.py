def unique(elements):
    seen = set()
    return [x for x in elements if not (x in seen or seen.add(x))]
