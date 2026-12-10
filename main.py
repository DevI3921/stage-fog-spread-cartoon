
import pygame
import random
import math
import sys

pygame.init()

# Window settings
WIDTH, HEIGHT = 1100, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Stage Fog Spread Cartoon")

clock = pygame.time.Clock()

# Colors
BG = (8, 15, 38)
PANEL = (15, 35, 75)
BLUE = (20, 85, 180)
CYAN = (30, 210, 230)
WHITE = (240, 245, 255)
GREY = (110, 125, 150)
GREEN = (40, 210, 160)
RED = (235, 85, 105)

# Fonts
title_font = pygame.font.SysFont("arial", 32, bold=True)
heading_font = pygame.font.SysFont("arial", 21, bold=True)
font = pygame.font.SysFont("arial", 17)
small_font = pygame.font.SysFont("arial", 14)

# Stage area
STAGE = pygame.Rect(350, 175, 700, 420)

# Fog settings
fog_x = 470
fog_y = 380
intensity = 65
spread = 180
fog_active = True
dragging = False

particles = []

def create_particle():
    angle = random.uniform(0, math.pi * 2)
    distance = random.uniform(0, 12)

    return {
        "x": fog_x + math.cos(angle) * distance,
        "y": fog_y + math.sin(angle) * distance,
        "radius": random.randint(12, 27),
        "alpha": random.randint(35, 90),
        "speed": random.uniform(0.3, 1.2),
        "drift": random.uniform(-0.5, 0.5)
    }

def draw_text(text, x, y, color=WHITE, font_type=font):
    image = font_type.render(str(text), True, color)
    screen.blit(image, (x, y))

def draw_button(rect, text, color):
    pygame.draw.rect(screen, color, rect, border_radius=7)
    label = heading_font.render(text, True, WHITE)
    screen.blit(label, label.get_rect(center=rect.center))

def draw_slider(x, y, width, value, maximum, label):
    draw_text(label, x, y - 28, WHITE)
    pygame.draw.rect(screen, GREY, (x, y, width, 9), border_radius=5)

    position = x + int((value / maximum) * width)

    pygame.draw.rect(
        screen, CYAN,
        (x, y, position - x, 9),
        border_radius=5
    )

    pygame.draw.circle(screen, WHITE, (position, y + 4), 9)
    draw_text(str(value), x + width + 15, y - 8, CYAN)

def draw_stage():
    pygame.draw.rect(screen, PANEL, STAGE, border_radius=8)
    pygame.draw.rect(screen, CYAN, STAGE, 2, border_radius=8)

    draw_text("BACK OF STAGE", 620, 140, CYAN, heading_font)
    draw_text("AUDIENCE / FRONT OF STAGE",
              570, 605, CYAN, heading_font)

    # Stage grid
    for x in range(STAGE.left, STAGE.right, 58):
        pygame.draw.line(
            screen, (40, 75, 115),
            (x, STAGE.top), (x, STAGE.bottom), 1
        )

    for y in range(STAGE.top, STAGE.bottom, 52):
        pygame.draw.line(
            screen, (40, 75, 115),
            (STAGE.left, y), (STAGE.right, y), 1
        )

def draw_fog():
    fog_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    for particle in particles:
        radius = int(particle["radius"])

        pygame.draw.circle(
            fog_surface,
            (185, 205, 225, particle["alpha"]),
            (int(particle["x"]), int(particle["y"])),
            radius
        )

    screen.blit(fog_surface, (0, 0))

def update_fog():
    global particles

    if fog_active:
        for _ in range(max(1, intensity // 15)):
            if len(particles) < 300:
                particles.append(create_particle())

    for particle in particles[:]:
        particle["x"] += particle["drift"]
        particle["y"] -= particle["speed"]

        distance = math.sqrt(
            (particle["x"] - fog_x) ** 2 +
            (particle["y"] - fog_y) ** 2
        )

        if distance > spread or particle["alpha"] <= 2:
            particles.remove(particle)
        else:
            particle["alpha"] -= 0.25
            particle["radius"] += 0.025

def draw_dashboard():
    pygame.draw.rect(screen, PANEL, (20, 20, 1060, 105),
                     border_radius=12)

    draw_text("STAGE FOG SPREAD CARTOON",
              40, 32, CYAN, title_font)

    draw_text("Move a fog source and visualize theatrical fog",
              42, 78, WHITE)

    draw_text("FOG INTENSITY", 40, 145, CYAN, heading_font)
    draw_text(f"{intensity}%", 190, 145, WHITE, heading_font)

    draw_text("FOG SPREAD", 40, 185, CYAN, heading_font)
    draw_text(f"{spread} px", 190, 185, WHITE, heading_font)

    draw_text("SOURCE POSITION", 40, 225, CYAN, heading_font)
    draw_text(f"X: {fog_x}  Y: {fog_y}", 40, 255)

    draw_text("STATUS", 40, 295, CYAN, heading_font)
    draw_text("ACTIVE" if fog_active else "PAUSED",
              40, 325, GREEN if fog_active else RED,
              heading_font)

def main():
    global intensity, spread, fog_x, fog_y
    global fog_active, dragging, particles

    running = True

    intensity_slider = pygame.Rect(40, 410, 240, 12)
    spread_slider = pygame.Rect(40, 490, 240, 12)

    start_button = pygame.Rect(40, 545, 110, 40)
    pause_button = pygame.Rect(165, 545, 115, 40)
    reset_button = pygame.Rect(40, 605, 240, 40)

    while running:
        clock.tick(60)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos

                if math.hypot(mx - fog_x, my - fog_y) < 25:
                    dragging = True

                elif intensity_slider.inflate(15, 25).collidepoint(event.pos):
                    intensity = max(
                        0, min(100,
                        int((mx - intensity_slider.x) /
                            intensity_slider.width * 100))
                    )

                elif spread_slider.inflate(15, 25).collidepoint(event.pos):
                    spread = max(
                        40, min(350,
                        int((mx - spread_slider.x) /
                            spread_slider.width * 350))
                    )

                elif start_button.collidepoint(event.pos):
                    fog_active = True

                elif pause_button.collidepoint(event.pos):
                    fog_active = False

                elif reset_button.collidepoint(event.pos):
                    particles.clear()
                    intensity = 65
                    spread = 180
                    fog_x = 470
                    fog_y = 380
                    fog_active = True

            elif event.type == pygame.MOUSEBUTTONUP:
                dragging = False

            elif event.type == pygame.MOUSEMOTION and dragging:
                mx, my = event.pos

                fog_x = max(STAGE.left + 15,
                            min(STAGE.right - 15, mx))
                fog_y = max(STAGE.top + 15,
                            min(STAGE.bottom - 15, my))

        update_fog()

        screen.fill(BG)

        draw_dashboard()
        draw_stage()
        draw_fog()

        # Fog source pin
        pygame.draw.circle(screen, RED, (fog_x, fog_y), 13)
        pygame.draw.circle(screen, WHITE, (fog_x, fog_y), 13, 2)
        draw_text("FOG SOURCE", fog_x + 18, fog_y - 10, WHITE,
                  small_font)

        # Controls panel
        pygame.draw.rect(screen, PANEL, (20, 380, 300, 290),
                         border_radius=10)

        draw_text("FOG CONTROLS", 40, 390, CYAN, heading_font)

        draw_slider(40, 445, 240, intensity, 100,
                    "Intensity")

        draw_slider(40, 525, 240, spread, 350,
                    "Spread")

        draw_button(start_button, "START", GREEN)
        draw_button(pause_button, "PAUSE", RED)
        draw_button(reset_button, "RESET", BLUE)

        draw_text(
            f"Fog particles: {len(particles)}",
            365, 650, WHITE
        )

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
