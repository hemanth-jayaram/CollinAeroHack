"""
4x4 Rubik's Cube State Representation and Move Engine
Implements cube state, face rotations, and move notation parsing for 4x4 cube.
"""

import random
from typing import List, Dict, Tuple

class Cube4x4:
    """
    Represents a 4x4 Rubik's Cube with 6 faces (U, D, F, B, L, R)
    Each face is a 4x4 grid represented as a list of 16 stickers.
    """
    
    # Face colors mapping
    COLORS = {
        'U': 'W',  # White (Up)
        'D': 'Y',  # Yellow (Down)
        'F': 'G',  # Green (Front)
        'B': 'B',  # Blue (Back)
        'L': 'O',  # Orange (Left)
        'R': 'R'   # Red (Right)
    }
    
    # Face adjacency mapping for edge moves
    ADJACENT_FACES = {
        'U': ['F', 'R', 'B', 'L'],
        'D': ['F', 'L', 'B', 'R'],
        'F': ['U', 'R', 'D', 'L'],
        'B': ['U', 'L', 'D', 'R'],
        'L': ['U', 'F', 'D', 'B'],
        'R': ['U', 'B', 'D', 'F']
    }
    
    def __init__(self):
        """Initialize a solved 4x4 cube state."""
        self.faces = {}
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            self.faces[face] = [self.COLORS[face]] * 16  # 4x4 = 16 stickers per face
    
    def rotate_face_cw(self, face: str) -> None:
        """
        Rotate a face clockwise (90 degrees).
        
        Args:
            face: Face to rotate ('U', 'D', 'F', 'B', 'L', 'R')
        """
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Get the face stickers
        stickers = self.faces[face]
        
        # Rotate the face clockwise (4x4 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
        # Rotated:  [12,8,4,0,13,9,5,1,14,10,6,2,15,11,7,3]
        rotated = [
            stickers[12], stickers[8], stickers[4], stickers[0],
            stickers[13], stickers[9], stickers[5], stickers[1],
            stickers[14], stickers[10], stickers[6], stickers[2],
            stickers[15], stickers[11], stickers[7], stickers[3]
        ]
        
        self.faces[face] = rotated
    
    def rotate_face_ccw(self, face: str) -> None:
        """
        Rotate a face counter-clockwise (90 degrees).
        
        Args:
            face: Face to rotate ('U', 'D', 'F', 'B', 'L', 'R')
        """
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Get the face stickers
        stickers = self.faces[face]
        
        # Rotate the face counter-clockwise (4x4 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
        # Rotated:  [3,7,11,15,2,6,10,14,1,5,9,13,0,4,8,12]
        rotated = [
            stickers[3], stickers[7], stickers[11], stickers[15],
            stickers[2], stickers[6], stickers[10], stickers[14],
            stickers[1], stickers[5], stickers[9], stickers[13],
            stickers[0], stickers[4], stickers[8], stickers[12]
        ]
        
        self.faces[face] = rotated
    
    def rotate_face_180(self, face: str) -> None:
        """
        Rotate a face 180 degrees.
        
        Args:
            face: Face to rotate ('U', 'D', 'F', 'B', 'L', 'R')
        """
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Get the face stickers
        stickers = self.faces[face]
        
        # Rotate the face 180 degrees (4x4 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
        # Rotated:  [15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]
        rotated = [
            stickers[15], stickers[14], stickers[13], stickers[12],
            stickers[11], stickers[10], stickers[9], stickers[8],
            stickers[7], stickers[6], stickers[5], stickers[4],
            stickers[3], stickers[2], stickers[1], stickers[0]
        ]
        
        self.faces[face] = rotated
    
    def _get_adjacent_edges(self, face: str) -> List[Tuple[str, List[int]]]:
        """
        Get the adjacent edges for a face rotation.
        
        Args:
            face: The face being rotated
            
        Returns:
            List of (adjacent_face, edge_indices) tuples
        """
        # Define which edges of adjacent faces are affected
        # For 4x4, we need to map edges properly like 3x3 but with 4x4 indices
        # Each edge should be 4 stickers that move together as a unit
        edge_mapping = {
            'U': [
                ('F', [12, 13, 14, 15]),  # Top edge of F
                ('R', [0, 4, 8, 12]),     # Left edge of R  
                ('B', [0, 1, 2, 3]),      # Bottom edge of B
                ('L', [3, 7, 11, 15])     # Right edge of L
            ],
            'D': [
                ('F', [0, 1, 2, 3]),      # Bottom edge of F
                ('L', [0, 4, 8, 12]),     # Left edge of L
                ('B', [12, 13, 14, 15]),  # Top edge of B
                ('R', [3, 7, 11, 15])     # Right edge of R
            ],
            'F': [
                ('U', [12, 13, 14, 15]),  # Bottom edge of U
                ('R', [0, 4, 8, 12]),     # Left edge of R
                ('D', [0, 1, 2, 3]),      # Top edge of D
                ('L', [3, 7, 11, 15])     # Right edge of L
            ],
            'B': [
                ('U', [0, 1, 2, 3]),      # Top edge of U
                ('L', [0, 4, 8, 12]),     # Left edge of L
                ('D', [12, 13, 14, 15]),  # Bottom edge of D
                ('R', [3, 7, 11, 15])     # Right edge of R
            ],
            'L': [
                ('U', [0, 4, 8, 12]),     # Left edge of U
                ('F', [0, 4, 8, 12]),     # Left edge of F
                ('D', [0, 4, 8, 12]),     # Left edge of D
                ('B', [3, 7, 11, 15])     # Right edge of B
            ],
            'R': [
                ('U', [3, 7, 11, 15]),    # Right edge of U
                ('B', [0, 4, 8, 12]),     # Left edge of B
                ('D', [3, 7, 11, 15]),    # Right edge of D
                ('F', [3, 7, 11, 15])     # Right edge of F
            ]
        }
        
        return edge_mapping[face]
    
    def _rotate_adjacent_edges(self, face: str, direction: str = "cw") -> None:
        """
        Rotate the adjacent edges when a face is rotated.
        
        Args:
            face: The face being rotated
            direction: "cw" for clockwise, "ccw" for counter-clockwise
        """
        adjacent_edges = self._get_adjacent_edges(face)
        
        # Store the current edge values
        edge_values = []
        for adj_face, edge_indices in adjacent_edges:
            edge_values.append([self.faces[adj_face][i] for i in edge_indices])
        
        # Rotate the edges based on direction
        if direction == "cw":
            # Clockwise: shift by one position
            for i in range(len(adjacent_edges)):
                adj_face, edge_indices = adjacent_edges[i]
                next_edge_values = edge_values[(i + 1) % len(edge_values)]
                
                # Apply the rotated edge values
                for j, edge_idx in enumerate(edge_indices):
                    self.faces[adj_face][edge_idx] = next_edge_values[j]
        else:
            # Counter-clockwise: shift by -1 position
            for i in range(len(adjacent_edges)):
                adj_face, edge_indices = adjacent_edges[i]
                prev_edge_values = edge_values[(i - 1) % len(edge_values)]
                
                # Apply the rotated edge values
                for j, edge_idx in enumerate(edge_indices):
                    self.faces[adj_face][edge_idx] = prev_edge_values[j]
    
    def _rotate_middle_edges(self, face: str, direction: str = "cw") -> None:
        """
        Rotate the middle edges for 4x4 cube.
        This handles the middle layer edges that are not part of the outer edge rotation.
        
        Args:
            face: The face being rotated
            direction: "cw" for clockwise, "ccw" for counter-clockwise
        """
        # Define middle edge mappings for 4x4
        # These are the inner edges that also need to rotate
        middle_edge_mapping = {
            'U': [
                ('F', [4, 5, 6, 7]),      # Second row of F
                ('R', [1, 5, 9, 13]),     # Second column of R
                ('B', [4, 5, 6, 7]),      # Second row of B
                ('L', [1, 5, 9, 13])      # Second column of L
            ],
            'D': [
                ('F', [8, 9, 10, 11]),    # Third row of F
                ('L', [1, 5, 9, 13]),     # Second column of L
                ('B', [8, 9, 10, 11]),    # Third row of B
                ('R', [1, 5, 9, 13])      # Second column of R
            ],
            'F': [
                ('U', [8, 9, 10, 11]),    # Third row of U
                ('R', [1, 5, 9, 13]),     # Second column of R
                ('D', [4, 5, 6, 7]),      # Second row of D
                ('L', [2, 6, 10, 14])     # Third column of L
            ],
            'B': [
                ('U', [4, 5, 6, 7]),      # Second row of U
                ('L', [1, 5, 9, 13]),     # Second column of L
                ('D', [8, 9, 10, 11]),    # Third row of D
                ('R', [2, 6, 10, 14])     # Third column of R
            ],
            'L': [
                ('U', [1, 5, 9, 13]),     # Second column of U
                ('F', [1, 5, 9, 13]),     # Second column of F
                ('D', [1, 5, 9, 13]),     # Second column of D
                ('B', [2, 6, 10, 14])     # Third column of B
            ],
            'R': [
                ('U', [2, 6, 10, 14]),    # Third column of U
                ('B', [1, 5, 9, 13]),     # Second column of B
                ('D', [2, 6, 10, 14]),    # Third column of D
                ('F', [2, 6, 10, 14])     # Third column of F
            ]
        }
        
        if face not in middle_edge_mapping:
            return
            
        middle_edges = middle_edge_mapping[face]
        
        # Store the current middle edge values
        middle_edge_values = []
        for adj_face, edge_indices in middle_edges:
            middle_edge_values.append([self.faces[adj_face][i] for i in edge_indices])
        
        # Rotate the middle edges based on direction
        if direction == "cw":
            # Clockwise: shift by one position
            for i in range(len(middle_edges)):
                adj_face, edge_indices = middle_edges[i]
                next_edge_values = middle_edge_values[(i + 1) % len(middle_edge_values)]
                
                # Apply the rotated edge values
                for j, edge_idx in enumerate(edge_indices):
                    self.faces[adj_face][edge_idx] = next_edge_values[j]
        else:
            # Counter-clockwise: shift by -1 position
            for i in range(len(middle_edges)):
                adj_face, edge_indices = middle_edges[i]
                prev_edge_values = middle_edge_values[(i - 1) % len(middle_edge_values)]
                
                # Apply the rotated edge values
                for j, edge_idx in enumerate(edge_indices):
                    self.faces[adj_face][edge_idx] = prev_edge_values[j]
    
    def move(self, notation: str) -> None:
        """
        Apply a move to the cube using standard notation.
        
        Args:
            notation: Move notation (e.g., "R", "U'", "F2", "Rw", "Lw'", "Fw2")
        """
        if not notation:
            return
        
        # Parse the notation
        if len(notation) >= 2 and notation[1] == 'w':
            # Wide move (e.g., Rw, Lw', Fw2)
            face = notation[0].upper()
            modifier = notation[2:] if len(notation) > 2 else ""
            is_wide = True
        else:
            # Regular move (e.g., R, U', F2)
            face = notation[0].upper()
            modifier = notation[1:] if len(notation) > 1 else ""
            is_wide = False
        
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Apply the move
        if modifier == "" or modifier == "1":
            # Clockwise rotation
            self.rotate_face_cw(face)
            if is_wide:
                # For wide moves, also rotate the opposite face
                opposite_face = self._get_opposite_face(face)
                self.rotate_face_cw(opposite_face)
            self._rotate_adjacent_edges(face, "cw")
            self._rotate_middle_edges(face, "cw")
        elif modifier == "'":
            # Counter-clockwise rotation
            self.rotate_face_ccw(face)
            if is_wide:
                # For wide moves, also rotate the opposite face
                opposite_face = self._get_opposite_face(face)
                self.rotate_face_ccw(opposite_face)
            self._rotate_adjacent_edges(face, "ccw")
            self._rotate_middle_edges(face, "ccw")
        elif modifier == "2":
            # 180 degree rotation
            self.rotate_face_180(face)
            if is_wide:
                # For wide moves, also rotate the opposite face
                opposite_face = self._get_opposite_face(face)
                self.rotate_face_180(opposite_face)
            # For 180, we need to rotate adjacent edges twice
            self._rotate_adjacent_edges(face, "cw")
            self._rotate_adjacent_edges(face, "cw")
            self._rotate_middle_edges(face, "cw")
            self._rotate_middle_edges(face, "cw")
        else:
            raise ValueError(f"Invalid move notation: {notation}")
    
    def _get_opposite_face(self, face: str) -> str:
        """Get the opposite face for wide moves."""
        opposite_faces = {
            'R': 'L',
            'L': 'R',
            'U': 'D',
            'D': 'U',
            'F': 'B',
            'B': 'F'
        }
        return opposite_faces.get(face, face)
    
    def convert_to_facelet_string(self) -> str:
        """
        Convert the cube state to a facelet string for the solver.
        For 4x4, we need to adapt the facelet representation.
        
        Returns:
            Facelet string representation
        """
        # For 4x4, we need to create a facelet string that represents the cube
        # This is a simplified approach - in practice, 4x4 solvers work differently
        facelet_order = ['U', 'R', 'F', 'D', 'L', 'B']
        facelet_string = ""
        
        for face in facelet_order:
            stickers = self.faces[face]
            facelet_string += "".join(stickers)
        
        return facelet_string
    
    def is_solved(self) -> bool:
        """
        Check if the cube is in a solved state.
        
        Returns:
            True if solved, False otherwise
        """
        for face, stickers in self.faces.items():
            # Check if all stickers on this face are the same color
            if len(set(stickers)) != 1:
                return False
        return True
    
    def scramble(self, num_moves: int = 40) -> List[str]:
        """
        Generate a random scramble sequence for 4x4 cube.
        Uses WCA-style scrambling with wide moves and better diversity.
        
        Args:
            num_moves: Number of moves in the scramble
            
        Returns:
            List of move notations
        """
        # 4x4 specific moves including wide moves
        faces = ['U', 'D', 'F', 'B', 'L', 'R']
        regular_modifiers = ['', "'", '2']
        wide_modifiers = ['w', "w'", 'w2']
        
        moves = []
        last_face = None
        last_last_face = None
        last_last_last_face = None  # Avoid 4 consecutive moves on same face
        
        # Track move types to ensure diversity
        move_types_used = {'regular': 0, 'wide': 0}
        
        for i in range(num_moves):
            # Avoid consecutive moves on the same face
            available_faces = [f for f in faces if f not in [last_face, last_last_face, last_last_last_face]]
            if not available_faces:
                available_faces = [f for f in faces if f != last_face]
            
            face = random.choice(available_faces)
            
            # Decide move type based on current distribution and position
            if i < num_moves // 3:  # First third: more wide moves
                move_type = 'wide' if random.random() < 0.6 else 'regular'
            elif i < 2 * num_moves // 3:  # Middle third: balanced
                move_type = 'wide' if random.random() < 0.4 else 'regular'
            else:  # Last third: more regular moves
                move_type = 'wide' if random.random() < 0.3 else 'regular'
            
            # Ensure we have a good mix of move types
            if move_types_used['wide'] < num_moves * 0.2:  # At least 20% wide moves
                move_type = 'wide'
            elif move_types_used['regular'] < num_moves * 0.3:  # At least 30% regular moves
                move_type = 'regular'
            
            # Choose modifier based on move type
            if move_type == 'wide':
                modifier = random.choice(wide_modifiers)
                move_types_used['wide'] += 1
            else:
                modifier = random.choice(regular_modifiers)
                move_types_used['regular'] += 1
            
            move = face + modifier
            moves.append(move)
            
            # Update history
            last_last_last_face = last_last_face
            last_last_face = last_face
            last_face = face
        
        return moves
    
    def print_state(self) -> None:
        """Print the current state of the cube."""
        for face, stickers in self.faces.items():
            print(f"{face}: {stickers}")
    
    def __str__(self) -> str:
        """String representation of the cube."""
        return f"Cube4x4({self.faces})"
    
    def __repr__(self) -> str:
        """Detailed string representation of the cube."""
        return self.__str__() 