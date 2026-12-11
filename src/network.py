import random
import numpy as np
from src.can import CANNode
from src.ping_pong import PingPongNode


def get_phys_latency(mu, sigma):
    return max(1.0, np.random.normal(mu, sigma))


def build_can_network(n, d):
    root_bounds = [[0.0, 1.0] for _ in range(d)]
    nodes = [CANNode(0, root_bounds, d)]

    for new_id in range(1, n):
        pt = np.random.rand(d)
        target = next(node for node in nodes if node.contains(pt))

        lengths = [b[1] - b[0] for b in target.bounds]
        split_dim = int(np.argmax(lengths))
        mid = (target.bounds[split_dim][0] + target.bounds[split_dim][1]) / 2.0

        new_bounds = [list(b) for b in target.bounds]
        new_bounds[split_dim] = [mid, target.bounds[split_dim][1]]
        target.bounds[split_dim] = [target.bounds[split_dim][0], mid]

        nodes.append(CANNode(new_id, new_bounds, d))

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if nodes[i].is_adjacent(nodes[j].bounds):
                nodes[i].neighbors.add(nodes[j])
                nodes[j].neighbors.add(nodes[i])

    return {node.id: node for node in nodes}


def build_pingpong_network(n, degree):
    network = {i: PingPongNode(i) for i in range(n)}
    all_ids = list(range(n))
    for i in range(n):
        candidates = [x for x in all_ids if x != i]
        network[i].neighbors = random.sample(candidates, degree)
    return network