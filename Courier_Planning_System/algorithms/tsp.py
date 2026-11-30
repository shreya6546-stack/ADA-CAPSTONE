from algorithms.dijkstra import dijkstra, get_path
def nearest_neighbor(graph, start, destinations):

    unvisited = destinations.copy()

    current = start

    route = [start]

    total_distance = 0

    legs = []

    while unvisited:

        distances, previous = dijkstra(graph, current)

        nearest = min(
            unvisited,
            key=lambda location: distances[location]
        )

        distance = distances[nearest]

        path = get_path(previous, current, nearest)

        legs.append({
            "from": current,
            "to": nearest,
            "distance": distance,
            "path": path
        })

        total_distance += distance

        route.append(nearest)

        unvisited.remove(nearest)

        current = nearest

    # Return to the warehouse

    distances, previous = dijkstra(graph, current)

    distance = distances[start]

    path = get_path(previous, current, start)

    legs.append({
        "from": current,
        "to": start,
        "distance": distance,
        "path": path
    })

    total_distance += distance

    route.append(start)

    return route, total_distance, legs