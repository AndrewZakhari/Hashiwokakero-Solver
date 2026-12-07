from __future__ import annotations
import random
from typing import Dict, List, Sequence, Tuple, Optional, Any
Connection = Tuple[Any, Any]
Chromosome = List[int]

                    
def _island_map(puzzle) -> Dict[Any, Any]:
    return {island.id: island for island in puzzle.islands}

                                  
def _edge_crosses(puzzle, edge1: Connection, edge2: Connection, islands: Dict[Any, Any]) -> bool:
    a = islands[edge1[0]]
    b = islands[edge1[1]]
    c = islands[edge2[0]]
    d = islands[edge2[1]]
    if {a.id, b.id} & {c.id, d.id}:
        return False
    if a.row == b.row and c.col == d.col:
        return min(a.col, b.col) < c.col < max(a.col, b.col) and min(c.row, d.row) < a.row < max(c.row, d.row)
    if a.col == b.col and c.row == d.row:
        return min(a.row, b.row) < c.row < max(a.row, b.row) and min(c.col, d.col) < a.col < max(c.col, d.col)
    return False

def _crossing_pairs(puzzle, chromosome: Sequence[int], connections: Sequence[Connection], islands: Dict[Any, Any]) -> List[Tuple[int, int]]:
    active = [i for i, count in enumerate(chromosome) if count > 0]
    crossings = []
    for pos, i in enumerate(active):
        for j in active[pos + 1:]:
            if _edge_crosses(puzzle, connections[i], connections[j], islands):
                crossings.append((i, j))
    return crossings

def _degrees(puzzle, chromosome: Sequence[int], connections: Sequence[Connection]) -> Dict[Any, int]:
    degree = {island.id: 0 for island in puzzle.islands}
    for count, (island1_id, island2_id) in zip(chromosome, connections):
        degree[island1_id] += count
        degree[island2_id] += count
    return degree

def _component_count(puzzle, chromosome: Sequence[int], connections: Sequence[Connection]) -> int:
    if not puzzle.islands:
        return 0
    adjacency = {island.id: [] for island in puzzle.islands}
    for count, (island1_id, island2_id) in zip(chromosome, connections):
        if count > 0:
            adjacency[island1_id].append(island2_id)
            adjacency[island2_id].append(island1_id)
    visited = set()
    components = 0
    for island in puzzle.islands:
        if island.id in visited:
            continue
        components += 1
        stack = [island.id]
        while stack:
            current = stack.pop()
            if current in visited:
                continue
            visited.add(current)
            for neighbor in adjacency[current]:
                if neighbor not in visited:
                    stack.append(neighbor)
    return components

                               
# Calculate chromosome fitness.
def _evaluate(puzzle, chromosome: Sequence[int], connections: Sequence[Connection], islands: Dict[Any, Any]) -> Tuple[float, bool, Dict[str, Any]]:
    degree = _degrees(puzzle, chromosome, connections)
    degree_error = sum((abs(degree[island.id] - island.required_bridges) for island in puzzle.islands))
    crossings = _crossing_pairs(puzzle, chromosome, connections, islands)
    components = _component_count(puzzle, chromosome, connections)
    penalty = 10 * degree_error + 8 * len(crossings) + 3 * max(0, components - 1)
    fitness = 1.0 / (1.0 + penalty)
    valid = degree_error == 0 and len(crossings) == 0 and (components <= 1)
    details = {'degree_error': degree_error, 'crossings': len(crossings), 'components': components, 'degrees': degree}
    return (fitness, valid, details)

                                  
# Fix invalid bridge counts.
def _repair_chromosome(puzzle, chromosome: Sequence[int], connections: Sequence[Connection], islands: Dict[Any, Any], rng: random.Random) -> Chromosome:
    genes = [max(0, min(2, int(value))) for value in chromosome]
    requirements = {island.id: island.required_bridges for island in puzzle.islands}
    for _ in range(max(1, len(puzzle.islands) * 3)):
        degree = _degrees(puzzle, genes, connections)
        overfull = [island_id for island_id, value in degree.items() if value > requirements[island_id]]
        if not overfull:
            break
        rng.shuffle(overfull)
        changed = False
        for island_id in overfull:
            incident = [i for i, edge in enumerate(connections) if genes[i] > 0 and island_id in edge]
            rng.shuffle(incident)
            for i in incident:
                if genes[i] > 0:
                    genes[i] -= 1
                    changed = True
                    break
        if not changed:
            break
    for _ in range(3):
        order = list(range(len(connections)))
        rng.shuffle(order)
        made_change = False
        for i in order:
            island1_id, island2_id = connections[i]
            degree = _degrees(puzzle, genes, connections)
            remaining1 = requirements[island1_id] - degree[island1_id]
            remaining2 = requirements[island2_id] - degree[island2_id]
            if remaining1 <= 0 or remaining2 <= 0 or genes[i] >= 2:
                continue
            if genes[i] == 0:
                candidate = list(genes)
                candidate[i] = 1
                if _crossing_pairs(puzzle, candidate, connections, islands):
                    continue
            amount = min(2 - genes[i], remaining1, remaining2)
            if amount <= 0:
                continue
            if amount == 2 and rng.random() < 0.35:
                amount = 1
            genes[i] += amount
            made_change = True
        if not made_change:
            break
    return genes

def _random_chromosome(puzzle, connections: Sequence[Connection], islands: Dict[Any, Any], rng: random.Random) -> Chromosome:
    genes = [rng.randint(0, 2) for _ in connections]
    return _repair_chromosome(puzzle, genes, connections, islands, rng)

                  
# Select a parent.
def _tournament_selection(population: Sequence[Chromosome], fitnesses: Sequence[float], rng: random.Random, tournament_size: int=3) -> Chromosome:
    size = min(tournament_size, len(population))
    candidates = rng.sample(range(len(population)), size)
    winner = max(candidates, key=lambda index: fitnesses[index])
    return list(population[winner])

                                   
# Combine two parents.
def _crossover(parent1: Sequence[int], parent2: Sequence[int], rng: random.Random) -> Tuple[Chromosome, Chromosome]:
    child1 = []
    child2 = []
    for gene1, gene2 in zip(parent1, parent2):
        if rng.random() < 0.5:
            child1.append(gene1)
            child2.append(gene2)
        else:
            child1.append(gene2)
            child2.append(gene1)
    return (child1, child2)

                        
# Change some genes.
def _mutate(chromosome: Sequence[int], mutation_rate: float, rng: random.Random) -> Chromosome:
    mutated = list(chromosome)
    for i in range(len(mutated)):
        if rng.random() < mutation_rate:
            choices = [value for value in (0, 1, 2) if value != mutated[i]]
            mutated[i] = rng.choice(choices)
    return mutated

def _apply_solution(puzzle, chromosome: Sequence[int], connections: Sequence[Connection]) -> bool:
    old_bridges = [(bridge.island1.id, bridge.island2.id, bridge.count) for bridge in puzzle.bridges]
    try:
        puzzle.reset_puzzle()
        for count, (island1_id, island2_id) in zip(chromosome, connections):
            if count > 0:
                puzzle.add_bridge(island1_id, island2_id, count)
        return True
    except (ValueError, AttributeError):
        try:
            puzzle.reset_puzzle()
            for island1_id, island2_id, count in old_bridges:
                puzzle.add_bridge(island1_id, island2_id, count)
        except (ValueError, AttributeError):
            pass
        return False

                            
# Run the Genetic Algorithm.
def genetic_algorithm(puzzle, population_size: int=100, generations: int=500, crossover_rate: float=0.8, mutation_rate: float=0.05, elitism_count: int=2, tournament_size: int=3, seed: Optional[int]=None, verbose: bool=False) -> bool:
    if population_size < 2:
        raise ValueError('population_size must be at least 2.')
    if generations < 1:
        raise ValueError('generations must be at least 1.')
    if not 0.0 <= crossover_rate <= 1.0:
        raise ValueError('crossover_rate must be between 0 and 1.')
    if not 0.0 <= mutation_rate <= 1.0:
        raise ValueError('mutation_rate must be between 0 and 1.')
    if not 0 <= elitism_count < population_size:
        raise ValueError('elitism_count must be between 0 and population_size.')
    if tournament_size < 1:
        raise ValueError('tournament_size must be at least 1.')
    if not puzzle.islands:
        return True
    total_required = sum((island.required_bridges for island in puzzle.islands))
    if total_required % 2 != 0:
        return False
    connections = puzzle.find_possible_connections()
    islands = _island_map(puzzle)
    rng = random.Random(seed)
    if not connections:
        empty = []
        _, valid, _ = _evaluate(puzzle, empty, connections, islands)
        return _apply_solution(puzzle, empty, connections) if valid else False
    population = [_random_chromosome(puzzle, connections, islands, rng) for _ in range(population_size)]
    best_chromosome = None
    best_fitness = -1.0
    best_details = None
    for generation in range(generations):
        evaluated = [_evaluate(puzzle, chromosome, connections, islands) for chromosome in population]
        fitnesses = [item[0] for item in evaluated]
        generation_best_index = max(range(len(population)), key=lambda index: fitnesses[index])
        if fitnesses[generation_best_index] > best_fitness:
            best_fitness = fitnesses[generation_best_index]
            best_chromosome = list(population[generation_best_index])
            best_details = evaluated[generation_best_index][2]
        for index, (fitness, valid, details) in enumerate(evaluated):
            if valid:
                if verbose:
                    print(f'GA: solution found at generation {generation + 1} (fitness={fitness:.6f}).')
                return _apply_solution(puzzle, population[index], connections)
        if verbose and (generation == 0 or (generation + 1) % 25 == 0 or generation == generations - 1):
            print(f"Generation {generation + 1}/{generations} | best fitness={best_fitness:.6f} | degree error={best_details['degree_error']} | crossings={best_details['crossings']} | components={best_details['components']}")
        ranked_indices = sorted(range(len(population)), key=lambda index: fitnesses[index], reverse=True)
        new_population = [list(population[index]) for index in ranked_indices[:elitism_count]]
        while len(new_population) < population_size:
            parent1 = _tournament_selection(population, fitnesses, rng, tournament_size)
            parent2 = _tournament_selection(population, fitnesses, rng, tournament_size)
            if rng.random() < crossover_rate:
                child1, child2 = _crossover(parent1, parent2, rng)
            else:
                child1, child2 = (list(parent1), list(parent2))
            child1 = _mutate(child1, mutation_rate, rng)
            child1 = _repair_chromosome(puzzle, child1, connections, islands, rng)
            new_population.append(child1)
            if len(new_population) < population_size:
                child2 = _mutate(child2, mutation_rate, rng)
                child2 = _repair_chromosome(puzzle, child2, connections, islands, rng)
                new_population.append(child2)
        population = new_population
    if verbose:
        print(f'GA: no valid solution found. Best fitness reached: {best_fitness:.6f}')
    return False
solve_genetic_algorithm = genetic_algorithm
