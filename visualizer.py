"""
Rubik's Cube Visualizer using Pygame
Provides real-time 2D visualization and animation of cube states.
"""

import pygame
import time
from typing import List, Tuple, Dict
from cube import Cube

class CubeVisualizer:
    """
    Pygame-based visualizer for Rubik's Cube.
    Displays all 6 faces in a 2D layout with real-time animation.
    """
    
    # Color mapping for faces
    COLORS = {
        'W': (255, 255, 255),  # White
        'Y': (255, 255, 0),    # Yellow
        'G': (0, 255, 0),      # Green
        'B': (0, 0, 255),      # Blue
        'O': (255, 165, 0),    # Orange
        'R': (255, 0, 0)       # Red
    }
    
    # Face layout in the window
    FACE_POSITIONS = {
        'U': (150, 50),   # Top
        'L': (50, 150),   # Left
        'F': (150, 150),  # Front
        'R': (250, 150),  # Right
        'B': (350, 150),  # Back
        'D': (150, 250)   # Bottom
    }
    
    def __init__(self, width: int = 600, height: int = 500):
        """
        Initialize the visualizer.
        
        Args:
            width: Window width
            height: Window height
        """
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Rubik's Cube Solver")
        
        # Font for text
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)
        
        # Clock for animation timing
        self.clock = pygame.time.Clock()
        
        # Animation settings
        self.animation_speed = 0.15  # seconds per move
        self.is_animating = False
        self.animation_start_time = 0
        self.current_animation_move = 0
        self.animation_moves = []
        self.animation_cube = None
        
        # Colors
        self.BLACK = (0, 0, 0)
        self.GRAY = (128, 128, 128)
        self.WHITE = (255, 255, 255)
        self.BLUE = (0, 100, 255)
        self.GREEN = (0, 200, 0)
        self.ORANGE = (255, 140, 0)
        
        # Button settings
        self.shuffle_button_rect = pygame.Rect(450, 50, 120, 40)
        self.solve_button_rect = pygame.Rect(450, 100, 120, 40)
        self.menu_button_rect = pygame.Rect(450, 150, 120, 40)
        self.quit_button_rect = pygame.Rect(450, 200, 120, 40)
        
    def draw_button(self, rect, text, color):
        """Draw a button with the given properties."""
        # Draw button with rounded corners effect
        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, self.BLACK, rect, 3)
        
        # Add a subtle highlight
        highlight_rect = pygame.Rect(rect.x + 2, rect.y + 2, rect.width - 4, rect.height // 3)
        highlight_color = tuple(min(255, c + 30) for c in color)
        pygame.draw.rect(self.screen, highlight_color, highlight_rect)
        
        # Draw text
        text_surface = self.font.render(text, True, self.WHITE)
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
        
    def draw_face(self, face: str, stickers: List[str], position: Tuple[int, int], size: int = 60) -> None:
        """
        Draw a single face of the cube.
        
        Args:
            face: Face name ('U', 'D', 'F', 'B', 'L', 'R')
            stickers: List of 9 sticker colors
            position: (x, y) position to draw the face
            size: Size of the face
        """
        x, y = position
        sticker_size = size // 3
        
        # Draw face background
        pygame.draw.rect(self.screen, self.GRAY, (x, y, size, size), 2)
        
        # Draw each sticker
        for i in range(9):
            row = i // 3
            col = i % 3
            sticker_x = x + col * sticker_size
            sticker_y = y + row * sticker_size
            
            # Get sticker color
            color_key = stickers[i]
            color = self.COLORS.get(color_key, self.WHITE)
            
            # Draw sticker
            pygame.draw.rect(self.screen, color, 
                           (sticker_x + 1, sticker_y + 1, sticker_size - 2, sticker_size - 2))
            
            # Draw border
            pygame.draw.rect(self.screen, self.BLACK, 
                           (sticker_x, sticker_y, sticker_size, sticker_size), 1)
        
        # Draw face label
        label = self.font.render(face, True, self.BLACK)
        self.screen.blit(label, (x + size + 5, y + size // 2 - 10))
    
    def draw_cube(self, cube: Cube, status_message: str = None) -> None:
        """
        Draw the entire cube state.
        
        Args:
            cube: The cube to visualize
            status_message: Optional status message to display
        """
        # Clear screen
        self.screen.fill(self.WHITE)
        
        # Draw title
        title = self.font.render("Rubik's Cube Solver", True, self.BLACK)
        self.screen.blit(title, (10, 10))
        
        # Draw each face
        for face, position in self.FACE_POSITIONS.items():
            stickers = cube.faces[face]
            self.draw_face(face, stickers, position)
        
        # Draw buttons
        self.draw_button(self.shuffle_button_rect, "SHUFFLE", self.ORANGE)
        self.draw_button(self.solve_button_rect, "SOLVE", self.BLUE)
        self.draw_button(self.menu_button_rect, "MENU", (128, 0, 128))  # Purple for MENU
        self.draw_button(self.quit_button_rect, "QUIT", (200, 0, 0))
        
        # Create dedicated status area at bottom left
        status_area_y = self.height - 120  # Fixed position for status area
        status_area_height = 60  # Fixed height for status area
        
        # Draw status area background
        status_bg_rect = pygame.Rect(10, status_area_y, 350, status_area_height)
        pygame.draw.rect(self.screen, (240, 240, 240), status_bg_rect)  # Light gray background
        pygame.draw.rect(self.screen, (200, 200, 200), status_bg_rect, 2)  # Border
        
        # Draw status text
        if status_message:
            # Display the custom status message with text wrapping
            status_color = (0, 100, 200)  # Blue for algorithm status
            self._draw_wrapped_text(f"Status: {status_message}", 15, status_area_y + 10, 340, status_color)
        else:
            # Display default status
            status_text = "Solved" if cube.is_solved() else "Scrambled"
            status_color = self.GREEN if cube.is_solved() else (255, 0, 0)
            status = self.font.render(f"Status: {status_text}", True, status_color)
            self.screen.blit(status, (15, status_area_y + 10))
        
        # Draw instructions at bottom right (moved up to avoid overlap)
        instructions = [
            "Instructions:",
            "Click SHUFFLE to scramble the cube",
            "Click SOLVE to solve the cube",
            "Click MENU to return to menu",
            "Click QUIT to exit",
            "Press H to shuffle (keyboard)",
            "Press S to solve (keyboard)",
            "Press M to return to menu (keyboard)",
            "Press Q to quit (keyboard)"
        ]
        
        # Calculate position to align instructions at bottom right, above status area
        instruction_start_y = self.height - 200  # Moved up to avoid overlap
        
        for i, instruction in enumerate(instructions):
            text = self.small_font.render(instruction, True, self.BLACK)
            self.screen.blit(text, (380, instruction_start_y + i * 18))
        
        # Update display
        pygame.display.flip()
    
    def _draw_wrapped_text(self, text: str, x: int, y: int, max_width: int, color: tuple) -> None:
        """Draw text with wrapping to fit within the specified width."""
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            test_surface = self.font.render(test_line, True, color)
            
            if test_surface.get_width() <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    # Single word is too long, split it
                    lines.append(word)
                    current_line = []
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Draw the wrapped text
        for i, line in enumerate(lines):
            if i >= 2:  # Limit to 2 lines to prevent overflow
                break
            line_surface = self.font.render(line, True, color)
            self.screen.blit(line_surface, (x, y + i * 25))
    
    def animate_solution(self, cube: Cube, moves: List[str], 
                        delay: float = 0.5, show_progress: bool = True) -> None:
        """
        Animate the solution step by step.
        
        Args:
            cube: The cube to animate
            moves: List of moves to apply
            delay: Delay between moves in seconds
            show_progress: Whether to show progress information
        """
        if not moves:
            return
        
        # Create a copy of the cube for animation
        animation_cube = Cube()
        animation_cube.faces = cube.faces.copy()
        
        print(f"Animating solution with {len(moves)} moves...")
        
        for i, move in enumerate(moves):
            # Apply the move
            animation_cube.move(move)
            
            # Show progress in status bar with move details
            if show_progress:
                progress_text = f"Animating: Move {i+1}/{len(moves)} - {move}"
                self.draw_cube(animation_cube, progress_text)
            else:
                self.draw_cube(animation_cube)
            
            # Force display update
            pygame.display.flip()
            
            # Add a brief pause to make changes more visible
            pygame.time.wait(25)
            
            # Handle events and maintain responsive interface
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return
                    elif event.key == pygame.K_SPACE:
                        # Pause/resume animation
                        input("Press Enter to continue...")
            
            # Use pygame clock for timing instead of time.sleep
            # This keeps the interface responsive
            start_time = pygame.time.get_ticks()
            while pygame.time.get_ticks() - start_time < delay * 1000:
                # Keep the interface responsive during delay
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            return
                self.clock.tick(120)  # Maintain 120 FPS for smoother animation
        
        # Update the original cube to the solved state
        cube.faces = animation_cube.faces.copy()
        
        # Show final status
        self.draw_cube(cube, "Animation complete! Cube solved!")
        
        print("Animation complete!")
    
    def handle_events(self):
        """Handle pygame events and return action."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.shuffle_button_rect.collidepoint(event.pos):
                    return "shuffle"
                elif self.solve_button_rect.collidepoint(event.pos):
                    return "solve"
                elif self.menu_button_rect.collidepoint(event.pos):
                    return "menu" # New MENU button
                elif self.quit_button_rect.collidepoint(event.pos):
                    return "quit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                    return "quit"
                elif event.key == pygame.K_s:
                    return "solve"
                elif event.key == pygame.K_h:
                    return "shuffle"
        return None
    
    def close(self) -> None:
        """Close the visualizer."""
        pygame.quit()

def test_visualizer():
    """Test the visualizer with a simple cube."""
    visualizer = CubeVisualizer()
    cube = Cube()
    
    # Apply a simple scramble
    scramble_moves = ["R", "U", "R'", "U'", "F", "R", "U", "R'", "U'", "F'"]
    for move in scramble_moves:
        cube.move(move)
    
    print("Testing visualizer...")
    print("Click SHUFFLE button or press H to shuffle")
    print("Click SOLVE button or press S to solve")
    print("Click QUIT button or press Q to quit")
    
    # Run interactive mode
    running = True
    while running:
        action = visualizer.handle_events()
        if action == "quit":
            running = False
        elif action == "solve":
            print("Solve button clicked!")
            # Here you would call the solver
            running = False
        elif action == "shuffle":
            print("Shuffle button clicked!")
            # Here you would shuffle the cube
            running = False
        elif action == "menu":
            print("Menu button clicked!")
            # Here you would navigate to the menu
            running = False
        
        visualizer.draw_cube(cube)
        time.sleep(0.1)
    
    visualizer.close()

if __name__ == "__main__":
    test_visualizer() 