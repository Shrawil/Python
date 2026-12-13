def subsets(items, i=0, current=None):
    if current is None:
        current = []
    if i == len(items):              # base case: decided on every item
        print(current)
        return
    subsets(items, i + 1, current)               # skip items[i]
    current.append(items[i])
    subsets(items, i + 1, current)               # include items[i]
    current.pop()                                # undo the choice (backtrack)

subsets([1, 2, 3])