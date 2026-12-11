from collections import deque
import random


class PingPongNode:

    def __init__(self, node_id):
        self.id = node_id
        self.neighbors = []
        self.is_alive = True

    def route_bfs(self, target_id, network_nodes, latency_func):
        """Параллельный волновой BFS (PING) с возвратом PONG по дереву предков."""
        if self.id == target_id:
            return self, 0, 0.0, 0, True

        visited_parent = {self.id: None}
        queue = deque([self.id])
        ping_messages = 0
        found = False

        while queue:
            curr_id = queue.popleft()
            curr_node = network_nodes[curr_id]

            for neighbor_id in curr_node.neighbors:
                neighbor = network_nodes[neighbor_id]
                if not neighbor.is_alive:
                    continue

                if neighbor_id == visited_parent[curr_id]:
                    continue

                ping_messages += 1

                if neighbor_id not in visited_parent:
                    visited_parent[neighbor_id] = curr_id
                    if neighbor_id == target_id:
                        found = True
                        break
                    queue.append(neighbor_id)

            if found:
                break

        if not found:
            return (
                None,
                0,
                len(visited_parent) * 2.0,
                ping_messages,
                False,
            )

        # Трассировка PONG по обратному пути
        pong_hops = 0
        curr = target_id
        while curr != self.id:
            curr = visited_parent[curr]
            pong_hops += 1

        pong_messages = pong_hops
        total_messages = ping_messages + pong_messages
        total_latency = (pong_hops * latency_func()) + (
            pong_hops * latency_func()
        )

        return (
            network_nodes[target_id],
            pong_hops,
            total_latency,
            total_messages,
            True,
        )