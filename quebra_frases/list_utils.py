def flatten(some_list, tuples=True):
    # only lists (and tuples, unless tuples=False) are expanded; a string
    # or any other item stays whole at every depth
    if isinstance(some_list, str):
        return [some_list]
    nested = (list, tuple) if tuples else list
    flat = []
    active = {id(some_list)}
    stack = [(some_list, iter(some_list))]
    while stack:
        container, iterator = stack[-1]
        for item in iterator:
            if isinstance(item, nested):
                if id(item) in active:
                    raise ValueError("Cannot flatten a cyclic list")
                active.add(id(item))
                stack.append((item, iter(item)))
                break
            flat.append(item)
        else:
            active.remove(id(container))
            stack.pop()
    return flat
