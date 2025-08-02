"""
2x2 Rubik's Cube State Representation and Move Engine
Implements cube state, face rotations, and move notation parsing for 2x2 cube.
"""

import random
from typing import List, Dict, Tuple

class Cube2x2:
    """
    Represents a 2x2 Rubik's Cube with 6 faces (U, D, F, B, L, R)
    Each face is a 2x2 grid represented as a list of 4 stickers.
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
        """Initialize a solved 2x2 cube state."""
        self.faces = {}
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            self.faces[face] = [self.COLORS[face]] * 4  # 2x2 = 4 stickers per face
    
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
        
        # Rotate the face clockwise (2x2 matrix rotation)
        # Original: [0,1,2,3] (top-left, top-right, bottom-left, bottom-right)
        # Rotated:  [2,0,3,1]
        rotated = [
            stickers[2], stickers[0],
            stickers[3], stickers[1]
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
        
        # Rotate the face counter-clockwise (2x2 matrix rotation)
        # Original: [0,1,2,3]
        # Rotated:  [1,3,0,2]
        rotated = [
            stickers[1], stickers[3],
            stickers[0], stickers[2]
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
        
        # Rotate the face 180 degrees (2x2 matrix rotation)
        # Original: [0,1,2,3]
        # Rotated:  [3,2,1,0]
        rotated = [
            stickers[3], stickers[2],
            stickers[1], stickers[0]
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
        # For 2x2, we only have 4 stickers per face, so we use the top/bottom edges
        edge_mapping = {
            'U': [('F', [0, 1]), ('R', [0, 1]), ('B', [0, 1]), ('L', [0, 1])],
            'D': [('F', [2, 3]), ('L', [2, 3]), ('B', [2, 3]), ('R', [2, 3])],
            'F': [('U', [2, 3]), ('R', [0, 2]), ('D', [0, 1]), ('L', [1, 3])],
            'B': [('U', [0, 1]), ('L', [0, 2]), ('D', [2, 3]), ('R', [1, 3])],
            'L': [('U', [0, 2]), ('F', [0, 2]), ('D', [0, 2]), ('B', [1, 3])],
            'R': [('U', [1, 3]), ('B', [0, 2]), ('D', [1, 3]), ('F', [1, 3])]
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
    
    def move(self, notation: str) -> None:
        """
        Apply a move to the cube using standard notation.
        
        Args:
            notation: Move notation (e.g., "R", "U'", "F2")
        """
        if not notation:
            return
        
        # Parse the notation
        face = notation[0].upper()
        modifier = notation[1:] if len(notation) > 1 else ""
        
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Apply the move
        if modifier == "" or modifier == "1":
            # Clockwise rotation
            self.rotate_face_cw(face)
            self._rotate_adjacent_edges(face, "cw")
        elif modifier == "'":
            # Counter-clockwise rotation
            self.rotate_face_ccw(face)
            self._rotate_adjacent_edges(face, "ccw")
        elif modifier == "2":
            # 180 degree rotation
            self.rotate_face_180(face)
            # For 180, we need to rotate adjacent edges twice
            self._rotate_adjacent_edges(face, "cw")
            self._rotate_adjacent_edges(face, "cw")
        else:
            raise ValueError(f"Invalid move notation: {notation}")
    
    def convert_to_facelet_string(self) -> str:
        """
        Convert the cube state to a facelet string for the solver.
        For 2x2, we need to adapt the facelet representation.
        
        Returns:
            Facelet string representation
        """
        # For 2x2, we need to create a facelet string that represents the cube
        # This is a simplified approach - in practice, 2x2 solvers work differently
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
        # First check if all faces have uniform colors
        for face, stickers in self.faces.items():
            # Check if all stickers on this face are the same color
            if len(set(stickers)) != 1:
                return False
        
        # For 2x2, if all faces are uniform, the cube should be solved
        # This is because 2x2 only has corners, and if all faces are uniform,
        # the corners must be in their correct positions and orientations
        return True
    
    def scramble(self, num_moves: int = 10) -> List[str]:
        """
        Generate a random scramble sequence.
        
        Args:
            num_moves: Number of moves in the scramble
            
        Returns:
            List of move notations
        """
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
    
    def print_state(self) -> None:
        """Print the current state of the cube."""
        for face, stickers in self.faces.items():
            print(f"{face}: {stickers}")
    
    def __str__(self) -> str:
        """String representation of the cube."""
        return f"Cube2x2({self.faces})"
    
    def __repr__(self) -> str:
        """Detailed string representation of the cube."""
        return self.__str__() 