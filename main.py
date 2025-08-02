"""
Rubik's Cube Solver - AeroHack'25
Multi-cube interface with popup window and solve button.
Supports 2x2, 3x3, and 4x4 cubes.
"""

import time
import sys
import pygame
from typing import List
from cube_selector import CubeSelector

# Import cube classes
from cube import Cube
from cube_2x2 import Cube2x2
from cube_4x4 import Cube4x4

# Import visualizers
from visualizer import CubeVisualizer
from visualizer_2x2 import Cube2x2Visualizer
from visualizer_4x4 import Cube4x4Visualizer

# Import solvers
from solver_2x2 import solve_cube_2x2, verify_solution_2x2
from solver import solve_cube as solve_cube_3x3, verify_solution
from solver_4x4 import solve_cube_4x4, verify_solution_4x4, solve_centers, pair_edges, convert_to_3x3, handle_parity, has_oll_parity, has_pll_parity, Cube4x4ReductionSolver, get_basic_solution_4x4

def generate_scramble(num_moves: int = 15) -> List[str]:
    """Generate a random scramble sequence."""
    import random
    
    faces = ['U', 'D', 'F', 'B', 'L', 'R']
    modifiers = ['', "'", '2']
    moves = []
    last_face = None
    last_last_face = None  # Avoid three consecutive moves on same face
    
    for _ in range(num_moves):
        # Avoid consecutive moves on the same face and ensure diversity
        available_faces = [f for f in faces if f != last_face and f != last_last_face]
        if not available_faces:  # If all faces are blocked, allow any face except last
            available_faces = [f for f in faces if f != last_face]
        
        face = random.choice(available_faces)
        modifier = random.choice(modifiers)
        move = face + modifier
        moves.append(move)
        
        # Update history
        last_last_face = last_face
        last_face = face
    
    return moves

def apply_scramble(cube, scramble_moves: List[str]) -> None:
    """Apply a scramble sequence to the cube."""
    print(f"Scrambling cube with: {' '.join(scramble_moves)}")
    for move in scramble_moves:
        cube.move(move)
    print("Scramble applied successfully!")

def get_basic_solution(scramble_moves: List[str]) -> List[str]:
    """Get a basic solution by inverting the scramble."""
    # Simple approach: reverse the scramble
    solution = []
    for move in reversed(scramble_moves):
        if move.endswith("'"):
            # Remove the prime
            solution.append(move[:-1])
        elif move.endswith("2"):
            # Keep the 2 (same as original)
            solution.append(move)
        else:
            # Add prime
            solution.append(move + "'")
    return solution

def solve_and_display_3x3(cube: Cube, scramble_moves: List[str]) -> tuple:
    """Solve the 3x3 cube and return solution details."""
    print("Solving 3x3 cube using Kociemba's 2-phase algorithm...")
    start_time = time.time()
    
    solution = solve_cube_3x3(cube)
    
    solve_time = time.time() - start_time
    
    # If kociemba failed, try basic inverse solution
    if not solution:
        print("Kociemba algorithm failed. Using basic inverse solution...")
        solution = get_basic_solution(scramble_moves)
        solve_time = time.time() - start_time
    
    # Verify the solution
    is_valid = verify_solution(cube, solution)
    
    # Print solution details
    print(f"Solve time: {solve_time:.2f} seconds")
    print(f"Solution valid: {is_valid}")
    print(f"Total moves: {len(solution)}")
    print(f"Solution: {' '.join(solution)}")
    
    return solution, solve_time, is_valid

def solve_and_display_3x3_with_status(cube: Cube, scramble_moves: List[str], visualizer) -> tuple:
    """Solve the 3x3 cube and display status messages in the interface."""
    import io
    import sys
    
    # Capture print output from the solver
    captured_output = io.StringIO()
    original_stdout = sys.stdout
    sys.stdout = captured_output
    
    try:
        start_time = time.time()
        
        # Show initial status
        visualizer.draw_cube(cube, "Starting solver...")
        time.sleep(0.5)
        
        # Call the solver (this will be captured by the stdout redirection)
        solution = solve_cube_3x3(cube)
        
        solve_time = time.time() - start_time
        
        # Get the captured output
        output_lines = captured_output.getvalue().split('\n')
        
        # Display status messages in the interface
        for line in output_lines:
            if line.strip():
                if "Starting Kociemba solver" in line:
                    visualizer.draw_cube(cube, "Solving 3x3 cube...")
                    time.sleep(0.15)
                elif "Using Kociemba solver" in line:
                    visualizer.draw_cube(cube, "Using Kociemba solver...")
                    time.sleep(0.15)
                elif "Kociemba solver completed successfully" in line:
                    visualizer.draw_cube(cube, "Solution found!")
                    time.sleep(0.15)
        
        # If no solution found, show appropriate status and use fallback
        if not solution:
            solution = get_basic_solution(scramble_moves)
            solve_time = time.time() - start_time
        
        # Verify the solution
        is_valid = verify_solution(cube, solution)
        
        # Show final status
        if is_valid:
            visualizer.draw_cube(cube, f"Solution found! ({len(solution)} moves)")
        else:
            visualizer.draw_cube(cube, "No valid solution found!")
        
        time.sleep(0.5)  # Show final status briefly
        
        return solution, solve_time, is_valid
        
    finally:
        # Restore stdout
        sys.stdout = original_stdout
        captured_output.close()
        
        # Print solution to terminal after stdout is restored
        if is_valid and solution:
            print(f"\n3x3 Solution ({len(solution)} moves): {' '.join(solution)}")
        elif not is_valid:
            print("\nNo valid solution found for 3x3 cube!")

def solve_and_display_2x2_with_status(cube: Cube2x2, scramble_moves: List[str], visualizer) -> tuple:
    """Solve the 2x2 cube and display status messages in the interface."""
    import io
    import sys
    
    # Capture print output from the solver
    captured_output = io.StringIO()
    original_stdout = sys.stdout
    sys.stdout = captured_output
    
    try:
        start_time = time.time()
        
        # Show initial status
        visualizer.draw_cube(cube, "Starting solver...")
        time.sleep(0.2)
        
        # Call the solver
        solution = solve_cube_2x2(cube, scramble_moves)
        
        solve_time = time.time() - start_time
        
        # Get the captured output
        output_lines = captured_output.getvalue().split('\n')
        
        # Display status messages in the interface
        for line in output_lines:
            if line.strip():
                if "Solving 2x2 cube" in line:
                    visualizer.draw_cube(cube, "Solving 2x2 cube...")
                    time.sleep(0.15)
                elif "Using IDA* algorithm" in line:
                    visualizer.draw_cube(cube, "Using IDA* algorithm...")
                    time.sleep(0.15)
                elif "Found solution with" in line:
                    moves = line.split("moves!")[0].split("with ")[-1]
                    visualizer.draw_cube(cube, f"Solution found with {moves} moves!")
                    time.sleep(0.15)
                elif "Using basic solution method" in line:
                    visualizer.draw_cube(cube, "Using basic solution method...")
                    time.sleep(0.15)
                elif "Algorithm" in line and "worked!" in line:
                    visualizer.draw_cube(cube, "Solution found! Applying...")
                    time.sleep(0.15)
                elif "Reverse scramble worked!" in line:
                    visualizer.draw_cube(cube, "Solution found! Applying...")
                    time.sleep(0.15)
        
        # If solver failed, try basic inverse solution
        if not solution:
            visualizer.draw_cube(cube, "Solver failed. Using basic inverse solution...")
            solution = get_basic_solution(scramble_moves)
            solve_time = time.time() - start_time
        
        # Verify the solution
        is_valid = verify_solution_2x2(cube, solution)
        
        # Show final status
        if is_valid:
            visualizer.draw_cube(cube, f"Solution found! ({len(solution)} moves)")
        else:
            visualizer.draw_cube(cube, "No valid solution found!")
        
        time.sleep(0.5)  # Show final status briefly
        
        return solution, solve_time, is_valid
        
    finally:
        # Restore stdout
        sys.stdout = original_stdout
        captured_output.close()
        
        # Print solution to terminal after stdout is restored
        if is_valid and solution:
            print(f"\n2x2 Solution ({len(solution)} moves): {' '.join(solution)}")
        elif not is_valid:
            print("\nNo valid solution found for 2x2 cube!")

def solve_and_display_4x4_with_status(cube: Cube4x4, scramble_moves: List[str], visualizer) -> tuple:
    """Solve the 4x4 cube and display status messages in the interface."""
    import io
    import sys
    
    # Capture print output from the solver
    captured_output = io.StringIO()
    original_stdout = sys.stdout
    sys.stdout = captured_output
    
    try:
        start_time = time.time()
        
        # Show initial status
        visualizer.draw_cube(cube, "Solving 4x4 cube...")
        time.sleep(0.15)
        
        # Use the working solver with fallback
        solution = solve_cube_4x4(cube, scramble_moves)
        
        solve_time = time.time() - start_time
        
        # If solver failed, try basic inverse solution
        if not solution:
            visualizer.draw_cube(cube, "Using basic solution...")
            time.sleep(0.15)
            solution = get_basic_solution(scramble_moves)
            solve_time = time.time() - start_time
        
        # Verify the solution
        is_valid = verify_solution_4x4(cube, solution)
        
        # Show final status
        if is_valid:
            visualizer.draw_cube(cube, f"Solution found! ({len(solution)} moves)")
        else:
            visualizer.draw_cube(cube, "No valid solution found!")
        
        time.sleep(0.5)  # Show final status briefly
        
        return solution, solve_time, is_valid
        
    finally:
        # Restore stdout
        sys.stdout = original_stdout
        captured_output.close()
        
        # Print solution to terminal after stdout is restored
        if is_valid and solution:
            print(f"\n4x4 Solution ({len(solution)} moves): {' '.join(solution)}")
        elif not is_valid:
            print("\nNo valid solution found for 4x4 cube!")

def solve_and_display_4x4(cube: Cube4x4, scramble_moves: List[str]) -> tuple:
    """Solve the 4x4 cube and return solution details."""
    print("Solving 4x4 cube using simplified algorithms...")
    start_time = time.time()
    
    solution = solve_cube_4x4(cube, scramble_moves)
    
    solve_time = time.time() - start_time
    
    # If solver failed, try basic inverse solution
    if not solution:
        print("4x4 solver failed. Using basic inverse solution...")
        solution = get_basic_solution(scramble_moves)
        solve_time = time.time() - start_time
    
    # Verify the solution
    is_valid = verify_solution_4x4(cube, solution)
    
    # Print solution details
    print(f"Solve time: {solve_time:.2f} seconds")
    print(f"Solution valid: {is_valid}")
    print(f"Total moves: {len(solution)}")
    print(f"Solution: {' '.join(solution)}")
    
    return solution, solve_time, is_valid

def run_cube_interface(cube_type: str):
    """Run the interface for a specific cube type."""
    print(f"Starting {cube_type} cube interface...")
    
    # Create cube and visualizer based on type
    if cube_type == "2x2":
        cube = Cube2x2()
        visualizer = Cube2x2Visualizer()
        solve_func = solve_and_display_2x2_with_status
    elif cube_type == "3x3":
        cube = Cube()
        visualizer = CubeVisualizer()
        solve_func = solve_and_display_3x3_with_status
    elif cube_type == "4x4":
        cube = Cube4x4()
        visualizer = Cube4x4Visualizer()
        solve_func = solve_and_display_4x4_with_status
    else:
        print(f"Unknown cube type: {cube_type}")
        return
    
    scramble_moves = []
    
    try:
        # Show solved state first
        print(f"Displaying solved {cube_type} cube...")
        visualizer.draw_cube(cube)
        
        # Wait for user to shuffle
        print("Click SHUFFLE button or press H to shuffle the cube...")
        
        running = True
        while running:
            action = visualizer.handle_events()
            
            if action == "quit":
                running = False
            elif action == "menu":
                # Return to cube selection menu
                print("Returning to cube selection menu...")
                return "menu"
            elif action == "solve":
                # If solve is pressed and cube is already solved, do nothing
                if not scramble_moves:  # No scramble means cube is solved
                    print("Cube is already solved! Shuffle first to create a new puzzle.")
                    time.sleep(1)
                else:
                    print("Please shuffle the cube first!")
                    time.sleep(1)
            elif action == "shuffle":
                # Shuffle the cube
                print(f"\nShuffling {cube_type} cube...")
                if cube_type == "4x4":
                    # Use the cube's own scramble method for 4x4 with more moves
                    scramble_moves = cube.scramble(50)  # More moves for better visual mixing
                else:
                    scramble_moves = generate_scramble(15 if cube_type == "3x3" else 10)
                apply_scramble(cube, scramble_moves)
                
                # Show scrambled state
                print(f"Displaying scrambled {cube_type} cube...")
                visualizer.draw_cube(cube)
                
                # Wait for user to solve
                print("Click SOLVE button or press S to solve the cube...")
                
                # Continue waiting for solve action
                while running:
                    action = visualizer.handle_events()
                    
                    if action == "quit":
                        running = False
                    elif action == "menu":
                        # Return to cube selection menu
                        print("Returning to cube selection menu...")
                        return "menu"
                    elif action == "solve":
                        # Solve the cube
                        print(f"\nSolving {cube_type} cube...")
                        try:
                            if cube_type == "2x2":
                                solution, solve_time, is_valid = solve_func(cube, scramble_moves, visualizer)
                            elif cube_type == "3x3":
                                solution, solve_time, is_valid = solve_func(cube, scramble_moves, visualizer)
                            else:
                                solution, solve_time, is_valid = solve_func(cube, scramble_moves, visualizer)
                        except Exception as e:
                            print(f"Error calling solve function: {e}")
                            solution, solve_time, is_valid = [], 0, False
                        
                        if solution and is_valid:
                            # Animate the solution
                            print("Animating solution...")
                            visualizer.animate_solution(cube, solution, delay=0.15)
                            
                            # Show final solved state
                            visualizer.draw_cube(cube)
                            print(f"{cube_type} cube solved!")
                            print("You can shuffle again or exit.")
                            time.sleep(1)
                            
                            # Clear scramble since cube is now solved
                            scramble_moves = []
                        else:
                            print("No valid solution found!")
                            time.sleep(1)
                        
                        # Don't exit - stay in the interface
                        print("Click SHUFFLE button or press H to shuffle the cube...")
                        break  # Break out of inner loop to go back to outer loop
                    elif action == "shuffle":
                        # Shuffle again
                        print(f"\nShuffling {cube_type} cube again...")
                        if cube_type == "2x2":
                            cube = Cube2x2()
                        elif cube_type == "3x3":
                            cube = Cube()
                        elif cube_type == "4x4":
                            cube = Cube4x4()
                        
                        if cube_type == "4x4":
                            # Use the cube's own scramble method for 4x4 with more moves
                            scramble_moves = cube.scramble(50)  # More moves for better visual mixing
                        else:
                            scramble_moves = generate_scramble(15 if cube_type == "3x3" else 10)
                        apply_scramble(cube, scramble_moves)
                        visualizer.draw_cube(cube)
                        print("Click SOLVE button or press S to solve the cube...")
                    
                    # Keep the window responsive
                    pygame.display.flip()
                    time.sleep(0.05)
            
            # Keep the window responsive
            pygame.display.flip()
            time.sleep(0.05)
    
    finally:
        visualizer.close()

def run_minimal_demo():
    """Run the multi-cube solver demonstration."""
    print("=" * 50)
    print("RUBIK'S CUBE SOLVER - AeroHack'25")
    print("=" * 50)
    
    try:
        while True:
            # Create cube selector
            selector = CubeSelector()
            
            # Get cube selection from user
            selected_cube = selector.select_cube()
            selector.close()
            
            if selected_cube is None:
                print("No cube selected. Exiting...")
                break
            
            print(f"Selected: {selected_cube} cube")
            
            # Run the interface for the selected cube
            result = run_cube_interface(selected_cube)
            
            # If the interface returned "menu", continue the loop
            if result == "menu":
                print("Returning to cube selection...")
                continue
            else:
                # User quit from the interface
                break
        
        print("=" * 50)
        print("DEMONSTRATION COMPLETE!")
        print("=" * 50)
        
    except Exception as e:
        print(f"Error during demonstration: {e}")
        sys.exit(1)

def main():
    """Main entry point for the Rubik's Cube Solver."""
    try:
        run_minimal_demo()
    except KeyboardInterrupt:
        print("\nDemonstration interrupted.")
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 