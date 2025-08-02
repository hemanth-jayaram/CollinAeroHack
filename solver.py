"""
Rubik's Cube Solver using Kociemba's 2-phase algorithm
Integrates with the kociemba library for optimal solutions.
"""

import sys
import os
import copy
from typing import List, Optional
from cube import Cube

# Try to import kociemba, fallback to a simple solver if not available
try:
    # Add the kociemba directory to the path
    kociemba_path = os.path.join(os.path.dirname(__file__), 'kociemba-master', 'kociemba-master')
    if os.path.exists(kociemba_path):
        sys.path.insert(0, kociemba_path)
    
    # Also try the specific path you added
    specific_kociemba_path = r"D:\CollinAeroHack\kociemba-master\kociemba-master"
    if os.path.exists(specific_kociemba_path):
        sys.path.insert(0, specific_kociemba_path)
    
    from kociemba import solve as kociemba_solve
    KOCIEMBA_AVAILABLE = True
    print("Kociemba library loaded successfully!")
except ImportError:
    print("Warning: kociemba library not found. Using fallback solver.")
    KOCIEMBA_AVAILABLE = False

def solve_cube(cube: Cube) -> List[str]:
    """
    Solve a Rubik's Cube using Kociemba's algorithm with fallback.
    
    Args:
        cube: The cube to solve
        
    Returns:
        List of moves to solve the cube
    """
    print("Starting Kociemba solver...")
    if not KOCIEMBA_AVAILABLE:
        print("Error: Kociemba library not available. Cannot solve cube.")
        return []
    
    try:
        # Convert cube to facelet string
        facelet_string = cube.convert_to_facelet_string()
        
        print("Using Kociemba solver...")
        # Use kociemba to solve
        solution = kociemba_solve(facelet_string)
        
        print("Kociemba solver completed successfully!")
        # Parse the solution into individual moves
        moves = solution.strip().split()
        
        return moves
        
    except Exception as e:
        print(f"Error using kociemba solver: {e}")
        return []

def verify_solution(cube: Cube, moves: List[str]) -> bool:
    """
    Verify that a solution actually solves the cube.
    
    Args:
        cube: The cube to test
        moves: List of moves to apply
        
    Returns:
        True if the moves solve the cube, False otherwise
    """
    if not moves:
        return False
    
    # Create a copy of the cube to test
    test_cube = Cube()
    test_cube.faces = copy.deepcopy(cube.faces)
    
    # Apply all moves
    for move in moves:
        test_cube.move(move)
    
    # Check if solved
    return test_cube.is_solved()

def optimize_solution(moves: List[str]) -> List[str]:
    """
    Optimize a solution by removing redundant moves.
    
    Args:
        moves: List of moves to optimize
        
    Returns:
        Optimized list of moves
    """
    if not moves:
        return moves
    
    optimized = []
    i = 0
    
    while i < len(moves):
        current_move = moves[i]
        
        # Check for cancellations (e.g., R R' = nothing)
        if i + 1 < len(moves):
            next_move = moves[i + 1]
            
            # Check if moves cancel each other
            if (current_move[0] == next_move[0] and 
                ((current_move.endswith("'") and not next_move.endswith("'")) or
                 (not current_move.endswith("'") and next_move.endswith("'")))):
                # Moves cancel, skip both
                i += 2
                continue
        
        # Check for double moves (e.g., R2 R2 = nothing)
        if i + 1 < len(moves):
            next_move = moves[i + 1]
            if (current_move[0] == next_move[0] and 
                current_move.endswith("2") and next_move.endswith("2")):
                # Double moves cancel, skip both
                i += 2
                continue
        
        optimized.append(current_move)
        i += 1
    
    return optimized

def get_solution_stats(moves: List[str]) -> dict:
    """
    Get statistics about a solution.
    
    Args:
        moves: List of moves in the solution
        
    Returns:
        Dictionary with solution statistics
    """
    if not moves:
        return {
            'move_count': 0,
            'face_distribution': {},
            'modifier_distribution': {}
        }
    
    face_count = {}
    modifier_count = {}
    
    for move in moves:
        face = move[0]
        modifier = move[1:] if len(move) > 1 else ""
        
        face_count[face] = face_count.get(face, 0) + 1
        modifier_count[modifier] = modifier_count.get(modifier, 0) + 1
    
    return {
        'move_count': len(moves),
        'face_distribution': face_count,
        'modifier_distribution': modifier_count
    }

def print_solution_analysis(moves: List[str]) -> None:
    """
    Print a detailed analysis of a solution.
    
    Args:
        moves: List of moves in the solution
    """
    stats = get_solution_stats(moves)
    
    print(f"\nSolution Analysis:")
    print(f"Total moves: {stats['move_count']}")
    print(f"Face distribution: {stats['face_distribution']}")
    print(f"Modifier distribution: {stats['modifier_distribution']}")
    
    if moves:
        print(f"Solution: {' '.join(moves)}")

# Test function
def test_solver():
    """Test the solver with a simple scramble."""
    cube = Cube()
    
    # Apply a simple scramble
    scramble_moves = ["R", "U", "R'", "U'"]
    for move in scramble_moves:
        cube.move(move)
    
    print("Testing solver...")
    print(f"Initial state: {cube.is_solved()}")
    
    # Try to solve
    solution = solve_cube(cube)
    print(f"Solution found: {len(solution)} moves")
    
    # Verify solution
    is_valid = verify_solution(cube, solution)
    print(f"Solution valid: {is_valid}")
    
    return solution

if __name__ == "__main__":
    test_solver() 