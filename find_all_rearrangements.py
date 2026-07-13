def find_all_rearrangements(string):
    if len(string) <= 1:
        return [string]

    rearrangements = []
    for i in range(len(string)):
        first_char = string[i]
        print("First Character", first_char)
        remaining_chars = string[:i] + string[i + 1:]
        print("Remaining Character", remaining_chars)
        for perm in find_all_rearrangements(remaining_chars):
            rearrangements.append(first_char + perm)
            print("ReArrangements added", rearrangements)

    return rearrangements


# Example usage:
string = "abc"
rearrangements = find_all_rearrangements(string)
print(rearrangements)
