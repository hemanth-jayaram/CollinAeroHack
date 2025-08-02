"""
Cube Selection Interface
Provides a simple interface for selecting cube size (2x2, 3x3, 4x4).
"""

import pygame
import sys
from typing import Optional

class CubeSelector:
    """
    Simple interface for selecting cube size.
    """
    
    def __init__(self, width: int = 450, height: int = 450):
        """
        Initialize the cube selector.
        
        Args:
            width: Window width
            height: Window height
        """
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Select Cube Size")
        
        # Font for text
        self.font = pygame.font.Font(None, 32)
        self.title_font = pygame.font.Font(None, 48)
        
        # Colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GRAY = (128, 128, 128)
        self.BLUE = (0, 100, 255)
        self.GREEN = (0, 200, 0)
        self.ORANGE = (255, 140, 0)
        self.RED = (255, 0, 0)
        
        # Button settings
        self.button_width = 220
        self.button_height = 55
        self.button_margin = 30
        
        # Calculate button positions - centered with proper spacing
        center_x = width // 2
        start_y = 110
        
        self.button_2x2_rect = pygame.Rect(
            center_x - self.button_width // 2,
            start_y,
            self.button_width,
            self.button_height
        )
        
        self.button_3x3_rect = pygame.Rect(
            center_x - self.button_width // 2,
            start_y + self.button_height + self.button_margin,
            self.button_width,
            self.button_height
        )
        
        self.button_4x4_rect = pygame.Rect(
            center_x - self.button_width // 2,
            start_y + 2 * (self.button_height + self.button_margin),
            self.button_width,
            self.button_height
        )
        
        self.quit_button_rect = pygame.Rect(
            center_x - self.button_width // 2,
            start_y + 3 * (self.button_height + self.button_margin),
            self.button_width,
            self.button_height
        )
    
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
    
    def draw(self):
        """Draw the cube selection interface."""
        # Clear screen
        self.screen.fill(self.WHITE)
        
        # Draw title
        title = self.title_font.render("Select Cube Size", True, self.BLACK)
        title_rect = title.get_rect(center=(self.width // 2, 60))
        self.screen.blit(title, title_rect)
        
        # Draw subtitle
        subtitle_font = pygame.font.Font(None, 24)
        subtitle = subtitle_font.render("Choose your cube size:", True, self.GRAY)
        subtitle_rect = subtitle.get_rect(center=(self.width // 2, 85))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Draw buttons
        self.draw_button(self.button_2x2_rect, "2x2 Cube", self.BLUE)
        self.draw_button(self.button_3x3_rect, "3x3 Cube", self.GREEN)
        self.draw_button(self.button_4x4_rect, "4x4 Cube", self.ORANGE)
        self.draw_button(self.quit_button_rect, "QUIT", self.RED)
        
        # Update display
        pygame.display.flip()
    
    def handle_events(self) -> Optional[str]:
        """Handle pygame events and return selected cube size or action."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.button_2x2_rect.collidepoint(event.pos):
                    return "2x2"
                elif self.button_3x3_rect.collidepoint(event.pos):
                    return "3x3"
                elif self.button_4x4_rect.collidepoint(event.pos):
                    return "4x4"
                elif self.quit_button_rect.collidepoint(event.pos):
                    return "quit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                    return "quit"
                elif event.key == pygame.K_1:
                    return "2x2"
                elif event.key == pygame.K_2:
                    return "3x3"
                elif event.key == pygame.K_3:
                    return "4x4"
        return None
    
    def select_cube(self) -> Optional[str]:
        """
        Run the cube selection interface.
        
        Returns:
            Selected cube size ("2x2", "3x3", "4x4") or None if quit
        """
        print("=" * 50)
        print("RUBIK'S CUBE SOLVER - AeroHack'25")
        print("=" * 50)
        print("Select your cube size:")
        print("Click 2x2, 3x3, or 4x4 button")
        print("Or press 1, 2, 3 on keyboard")
        print("Press Q or ESC to quit")
        print("=" * 50)
        
        running = True
        while running:
            action = self.handle_events()
            
            if action == "quit":
                running = False
                return None
            elif action in ["2x2", "3x3", "4x4"]:
                running = False
                return action
            
            self.draw()
            pygame.time.wait(100)
        
        return None
    
    def close(self):
        """Close the selector."""
        pygame.quit()

def test_selector():
    """Test the cube selector."""
    selector = CubeSelector()
    result = selector.select_cube()
    
    if result:
        print(f"Selected: {result}")
    else:
        print("No selection made")
    
    selector.close()

if __name__ == "__main__":
    test_selector() 