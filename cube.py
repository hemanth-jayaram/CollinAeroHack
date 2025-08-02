"""
Rubik's Cube State Representation and Move Engine
Implements cube state, face rotations, and move notation parsing.
"""

import random
from typing import List, Dict, Tuple

class Cube:
    """
    Represents a 3x3 Rubik's Cube with 6 faces (U, D, F, B, L, R)
    Each face is a 3x3 grid represented as a list of 9 stickers.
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
        """Initialize a solved cube state."""
        self.faces = {}
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            self.faces[face] = [self.COLORS[face]] * 9
    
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
        
        # Rotate the face clockwise (3x3 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8]
        # Rotated:  [6,3,0,7,4,1,8,5,2]
        rotated = [
            stickers[6], stickers[3], stickers[0],
            stickers[7], stickers[4], stickers[1], 
            stickers[8], stickers[5], stickers[2]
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
        
        # Rotate the face counter-clockwise (3x3 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8]
        # Rotated:  [2,5,8,1,4,7,0,3,6]
        rotated = [
            stickers[2], stickers[5], stickers[8],
            stickers[1], stickers[4], stickers[7],
            stickers[0], stickers[3], stickers[6]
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
        
        # Rotate the face 180 degrees (3x3 matrix rotation)
        # Original: [0,1,2,3,4,5,6,7,8]
        # Rotated:  [8,7,6,5,4,3,2,1,0]
        rotated = [
            stickers[8], stickers[7], stickers[6],
            stickers[5], stickers[4], stickers[3],
            stickers[2], stickers[1], stickers[0]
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
        # Simplified edge mapping that should work correctly
        edge_mapping = {
            'U': [('F', [6, 7, 8]), ('R', [0, 3, 6]), ('B', [0, 1, 2]), ('L', [2, 5, 8])],
            'D': [('F', [0, 1, 2]), ('L', [0, 3, 6]), ('B', [6, 7, 8]), ('R', [2, 5, 8])],
            'F': [('U', [6, 7, 8]), ('R', [0, 3, 6]), ('D', [0, 1, 2]), ('L', [2, 5, 8])],
            'B': [('U', [0, 1, 2]), ('L', [0, 3, 6]), ('D', [6, 7, 8]), ('R', [2, 5, 8])],
            'L': [('U', [0, 3, 6]), ('F', [0, 3, 6]), ('D', [0, 3, 6]), ('B', [2, 5, 8])],
            'R': [('U', [2, 5, 8]), ('B', [0, 3, 6]), ('D', [2, 5, 8]), ('F', [2, 5, 8])]
        }
        
        return edge_mapping[face]
    
    def _rotate_adjacent_edges(self, face: str, direction: str = "cw") -> None:
        """
        Rotate the adjacent edges when a face is rotated.
        
        Args:
            face: The face being rotated
            direction: "cw" for clockwise, "ccw" for counter-clockwise
        """
        # Re-enable edge rotation for visual animation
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
            notation: Move notation (e.g., 'U', 'U\'', 'U2', 'R', 'R\'', 'R2', etc.)
        """
        if not notation:
            return
        
        # Parse the notation
        face = notation[0].upper()
        modifier = notation[1:] if len(notation) > 1 else ""
        
        if face not in self.faces:
            raise ValueError(f"Invalid face: {face}")
        
        # Apply the rotation based on modifier
        if modifier == "":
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
            # Apply adjacent edge rotation twice (direction doesn't matter for 180)
            self._rotate_adjacent_edges(face, "cw")
            self._rotate_adjacent_edges(face, "cw")
        else:
            raise ValueError(f"Invalid modifier: {modifier}")
    
    def convert_to_facelet_string(self) -> str:
        """
        Convert cube state to Kociemba-compatible 54-character facelet string.
        
        Returns:
            54-character string representing the cube state
        """
        # Kociemba expects: U1,U2,U3,U4,U5,U6,U7,U8,U9,R1,R2,R3,R4,R5,R6,R7,R8,R9,
        # F1,F2,F3,F4,F5,F6,F7,F8,F9,D1,D2,D3,D4,D5,D6,D7,D8,D9,L1,L2,L3,L4,L5,L6,L7,L8,L9,B1,B2,B3,B4,B5,B6,B7,B8,B9
        # Each face is represented as 9 characters in reading order (left to right, top to bottom)
        facelet_order = ['U', 'R', 'F', 'D', 'L', 'B']
        
        facelet_string = ""
        for face in facelet_order:
            # Convert color stickers back to face names for kociemba
            face_stickers = []
            for sticker in self.faces[face]:
                # Convert color back to face name
                for face_name, color in self.COLORS.items():
                    if color == sticker:
                        face_stickers.append(face_name)
                        break
            facelet_string += ''.join(face_stickers)
        
        return facelet_string
    
    def is_solved(self) -> bool:
        """
        Check if the cube is in a solved state.
        
        Returns:
            True if solved, False otherwise
        """
        for face, stickers in self.faces.items():
            center_color = self.COLORS[face]
            if not all(sticker == center_color for sticker in stickers):
                return False
        return True
    
    def scramble(self, num_moves: int = 20) -> List[str]:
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
        
        for _ in range(num_moves):
            face = random.choice(faces)
            modifier = random.choice(modifiers)
            move = face + modifier
            moves.append(move)
            
            # Apply the move
            self.move(move)
        
        return moves
    
    def print_state(self) -> None:
        """Print the current state of the cube in a readable format."""
        print("Rubik's Cube State:")
        print("=" * 30)
        
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            print(f"\n{face} face ({self.COLORS[face]}):")
            stickers = self.faces[face]
            for i in range(0, 9, 3):
                print(f"  {stickers[i]} {stickers[i+1]} {stickers[i+2]}")
    
    def __str__(self) -> str:
        """String representation of the cube state."""
        return self.convert_to_facelet_string()
    
    def __repr__(self) -> str:
        """Detailed string representation for debugging."""
        return f"Cube(faces={self.faces})" 