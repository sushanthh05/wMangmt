from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
import math

class OptimizationAgent:
    def _compute_distance(self, loc1, loc2):
        # simple euclidean distance for mock
        return math.hypot(loc1[0] - loc2[0], loc1[1] - loc2[1])

    def optimize_routes(self, locations):
        """
        locations is a list of dicts: [{'id': 1, 'lat': 10.0, 'lon': 20.0}, ...]
        Returns an ordered list of location IDs representing the optimized route.
        Uses OR-Tools TSP solver.
        """
        if not locations:
            return []
        if len(locations) == 1:
            return [locations[0]['id']]
            
        # Create distance matrix
        num_locations = len(locations)
        distance_matrix = []
        for i in range(num_locations):
            row = []
            for j in range(num_locations):
                loc1 = (locations[i]['lat'], locations[i]['lon'])
                loc2 = (locations[j]['lat'], locations[j]['lon'])
                # Scale up to integer for OR-tools
                dist = int(self._compute_distance(loc1, loc2) * 10000)
                row.append(dist)
            distance_matrix.append(row)

        manager = pywrapcp.RoutingIndexManager(num_locations, 1, 0)
        routing = pywrapcp.RoutingModel(manager)

        def distance_callback(from_index, to_index):
            from_node = manager.IndexToNode(from_index)
            to_node = manager.IndexToNode(to_index)
            return distance_matrix[from_node][to_node]

        transit_callback_index = routing.RegisterTransitCallback(distance_callback)
        routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

        search_parameters = pywrapcp.DefaultRoutingSearchParameters()
        search_parameters.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC

        solution = routing.SolveWithParameters(search_parameters)

        if solution:
            route = []
            index = routing.Start(0)
            while not routing.IsEnd(index):
                node_index = manager.IndexToNode(index)
                route.append(locations[node_index]['id'])
                index = solution.Value(routing.NextVar(index))
            return route
            
        # Fallback if no solution found
        return [loc['id'] for loc in locations]
