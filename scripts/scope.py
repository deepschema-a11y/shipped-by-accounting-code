"""scope.py - is this thing in scope, and how urgently?"""
def scope(holds_data, others_rely, can_act):
    yes = sum([holds_data, others_rely, can_act])
    return ["out of scope", "note it", "review", "review first"][yes]

if __name__ == "__main__":
    print(scope(True, True, False))
    print(scope(False, False, False))
