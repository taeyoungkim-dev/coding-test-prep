import unittest

from algorithms import (
    bfs_shortest_path_length,
    binary_search,
    dfs_traversal,
    dijkstra_shortest_paths,
    merge_sort,
    sieve_of_eratosthenes,
)


class AlgorithmsTest(unittest.TestCase):
    def test_binary_search(self):
        nums = [1, 3, 5, 7, 9]
        self.assertEqual(binary_search(nums, 7), 3)
        self.assertEqual(binary_search(nums, 2), -1)

    def test_merge_sort(self):
        self.assertEqual(merge_sort([5, 3, 1, 4, 2]), [1, 2, 3, 4, 5])
        self.assertEqual(merge_sort([]), [])

    def test_bfs_shortest_path_length(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D", "E"],
            "D": ["F"],
            "E": [],
            "F": [],
        }
        self.assertEqual(bfs_shortest_path_length(graph, "A", "F"), 3)
        self.assertEqual(bfs_shortest_path_length(graph, "E", "F"), -1)

    def test_dfs_traversal(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": [],
            "D": [],
        }
        self.assertEqual(dfs_traversal(graph, "A"), ["A", "B", "D", "C"])
        self.assertEqual(dfs_traversal(graph, "X"), [])

    def test_dijkstra_shortest_paths(self):
        graph = {
            "A": [("B", 2), ("C", 5)],
            "B": [("C", 1), ("D", 4)],
            "C": [("D", 1)],
            "D": [],
        }
        self.assertEqual(dijkstra_shortest_paths(graph, "A")["D"], 4)
        self.assertEqual(dijkstra_shortest_paths(graph, "X"), {})

    def test_sieve_of_eratosthenes(self):
        self.assertEqual(sieve_of_eratosthenes(1), [])
        self.assertEqual(sieve_of_eratosthenes(20), [2, 3, 5, 7, 11, 13, 17, 19])


if __name__ == "__main__":
    unittest.main()
