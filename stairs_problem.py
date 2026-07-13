def stair_case_ways(n):
    if n == 0 or n == 1:
        return 1
    return stair_case_ways(n - 1) + stair_case_ways(n - 2)


def party(n):
    if n == 1:
        return 1
    elif n == 2:
        return 2
    else:
        return party(n - 1) + ((n - 1) * party(n - 2))


def decode_encode(arr, position):
    n = len(arr)
    if position >= n:
        return 1
    ways = 0
    if arr[position] != '0':
        ways = decode_encode(arr, position + 1)
    if ((position + 1 < n) and ((arr[position] == '1' and arr[position + 1] <= '9') or
                                (arr[position] == '2' and arr[position + 1] <= '6'))):
        ways += decode_encode(arr, position + 2)
    return ways


print(decode_encode("121", 0))


def calcuulat_hp(dungeon):
    rows, columns = len(dungeon), len(dungeon[0])

    def dfs(i, j):
        if i >= rows and j >= columns:
            return float("inf")
        if i == rows - 1 and j == columns - 1:
            return max(1, 1 - dungeon[i][j])
        right = dfs(i, j + 1)
        down = dfs(i + 1, j)
        min_needed = min(right, down)
        return min(1, min_needed - dungeon[i][j])

    return dfs(0, 0)


dungeion = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
calcuulat_hp(dungeion)

def create_histogram(data, bin_size):
    if not data:
        return {}

    min_val = min(data)
    max_val = max(data)

    bins = {}
    for num in data:
        bin_start = ((num - min_val) // bin_size) * bin_size + min_val
        bin_end = bin_start + bin_size - 1
        bin_label = f"{bin_start}-{bin_end}"

        if bin_label not in bins:
            bins[bin_label] = []
        bins[bin_label].append(num)

    sorted_bins = dict(sorted(bins.items(), key=lambda x: int(x[0].split('-')[0])))
    return sorted_bins
