import glob as g
p, = g.glob('/in*/*')
out = open(p.replace('in', 'out'), 'w')
for grid in g.re.findall('\n\D+', open(p).read()):
    width = grid.find('\n', 1)
    grid += '#' * width
    dist = {grid.find('S'): 0}
    queue = list(dist)
    for node in queue:
        for nxt in node - 1, node + 1, node - width, node + width:
            if nxt not in dist and grid[nxt] > '#':
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist.get(grid.find('E'), -1), file=out)
