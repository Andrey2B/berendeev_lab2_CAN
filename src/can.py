import numpy as np


class CANNode:

    def __init__(self, node_id, bounds, dimension_d):
        self.id = node_id
        self.bounds = (
            bounds
        )
        self.dimension_d = dimension_d
        self.neighbors = set()
        self.is_alive = True

    def get_centroid(self):
        return np.array([(b[0] + b[1]) / 2.0 for b in self.bounds])

    def contains(self, point):
        for i in range(self.dimension_d):
            if not (self.bounds[i][0] <= point[i] < self.bounds[i][1]):
                if point[i] == 1.0 and point[i] == self.bounds[i][1]:
                    continue
                return False
        return True

    def is_adjacent(self, other_bounds):
        touch_dim = 0
        overlap_dim = 0
        for i in range(self.dimension_d):
            a_min, a_max = self.bounds[i]
            b_min, b_max = other_bounds[i]

            if (
                abs(a_max - b_min) < 1e-9
                or abs(b_max - a_min) < 1e-9
                or (abs(a_max - 1.0) < 1e-9 and abs(b_min) < 1e-9)
                or (abs(b_max - 1.0) < 1e-9 and abs(a_min) < 1e-9)
            ):
                touch_dim += 1
            elif max(a_min, b_min) < min(a_max, b_max):
                overlap_dim += 1
            else:
                return False
        return touch_dim == 1 and overlap_dim == (self.dimension_d - 1)

    def route(self, target_point, network_nodes, latency_func):
        curr = self
        hops = 0
        messages = 0
        total_latency = 0.0
        visited = set()

        while True:
            hops += 1
            messages += 1
            total_latency += latency_func()

            if curr.id in visited:
                return None, hops, total_latency, messages, False
            visited.add(curr.id)

            if curr.contains(target_point):
                return curr, hops, total_latency, messages, True

            live_neighbors = [
                n for n in curr.neighbors if network_nodes[n.id].is_alive
            ]
            if not live_neighbors:
                return None, hops, total_latency, messages, False

            best_neighbor = None
            min_dist = float("inf")
            for neighbor in live_neighbors:
                dist = np.linalg.norm(neighbor.get_centroid() - target_point)
                if dist < min_dist:
                    min_dist = dist
                    best_neighbor = neighbor

            if best_neighbor is None or best_neighbor.id in visited:
                unvisited = [n for n in live_neighbors if n.id not in visited]
                if not unvisited:
                    return None, hops, total_latency, messages, False
                best_neighbor = unvisited[0]

            curr = best_neighbor
            if hops > 50:
                return None, hops, total_latency, messages, False