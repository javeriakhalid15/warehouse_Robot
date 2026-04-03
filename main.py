import argparse
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))
from src.utils import set_seed, load_config
from src.state import RobotState
from src.search import UniformCostSearch
from src.problem import WarehouseProblem

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--grid', default='simple_5x5')
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    set_seed(args.seed)
    from experiments.run_experiment import get_grid_from_csv
    grid = get_grid_from_csv(args.grid)
    if not grid:
        print('Grid not found')
        return
    package_positions = []
    delivery_pos = None
    start_pos = None
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == 'P':
                package_positions.append((i, j))
            elif grid[i][j] == 'D':
                delivery_pos = (i, j)
            elif grid[i][j] == 'S':
                start_pos = (i, j)
    problem = WarehouseProblem(grid, package_positions, delivery_pos)
    initial_state = RobotState(start_pos, frozenset())
    ucs = UniformCostSearch(problem)
    path, cost, nodes, time_taken = ucs.solve(initial_state)
    if path:
        print('Solution found!')
        print('Cost:', cost)
        print('Nodes expanded:', nodes)
    else:
        print('No solution found')

if __name__ == '__main__':
    main()
