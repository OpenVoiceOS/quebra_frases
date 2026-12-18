def flatten(some_list, tuples=True):
    # only lists (and tuples, unless tuples=False) are expanded; a string
    # or any other item stays whole at every depth
    nested = (list, tuple) if tuples else list
    flat = []
    stack = [iter(some_list)]
    while stack:
        for item in stack[-1]:
            if isinstance(item, nested):
                stack.append(iter(item))
                break
            flat.append(item)
        else:
            stack.pop()
    return flat
