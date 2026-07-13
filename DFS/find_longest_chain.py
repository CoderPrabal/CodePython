from collections import defaultdict


def find_longest_chain(events):
    graph = defaultdict(list)
    for event in events:
        name1, _, name2 = event.lower().split()
        graph[name2].append(name1)
    print("The graph created is {}".format(graph))

    def dfs(node, visited):
        visited.add(node)
        print("The visited nodes are {}".format(visited))
        print("The current visiting node is {}".format(node))
        max_length = 1
        for neighbor in graph[node]:
            print("The neighboring node of visited node are {}".format(neighbor))
            if neighbor not in visited:
                max_length = max(max_length, 1 + dfs(neighbor, visited))
                print("The max length is {}".format(max_length))
        visited.remove(node)
        return max_length

    return dfs("aman", set())


n, m = map(int, input().split())
print("The value of n is %s and m is %s", n, m)
events = [input().strip() for _ in range(n)]
print("The events are {}".format(events))
print(find_longest_chain(events))


def longest_chain(events):
    graph = defaultdict(list)
    for event in events:
        name1, _, name2 = event.lower().split()
        graph[name2].append(name1)

    def dfs(node, visited):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                mac
