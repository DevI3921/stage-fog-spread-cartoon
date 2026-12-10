
# IBM Bob Usage Documentation

## Project 16: Stage Fog Spread Cartoon

### 1. Project Information

Project Name: Stage Fog Spread Cartoon

Project Number: 16

Category: Theatre, Stagecraft & Live Production

Programming Language: Python

Framework: Pygame

Application Type: Desktop GUI Application

Execution Mode: Offline

API Requirement: Not Required

### 2. Project Objective

The objective of this project is to develop an interactive theatrical fog simulation.

The application allows users to move a fog source and observe a stylized fog cloud expanding across a virtual theatre stage.

Users can control fog intensity and spread radius using interactive sliders.

### 3. Development Environment

- Python 3
- Visual Studio Code
- Pygame
- Windows Operating System

### 4. Main Modules

1. Stage Visualization Module
   - Creates the virtual theatre stage.
   - Displays the backstage and audience areas.
   - Draws the stage grid.

2. Fog Source Module
   - Displays the fog source as a movable pin.
   - Supports mouse-based dragging.
   - Tracks source coordinates.

3. Fog Particle Module
   - Generates fog particles.
   - Animates particle movement.
   - Controls particle transparency.
   - Removes particles outside the selected spread radius.

4. Intensity Control Module
   - Allows users to adjust fog generation.
   - Supports values between 0 and 100.

5. Spread Control Module
   - Adjusts the fog coverage radius.
   - Updates the fog visualization dynamically.

6. Animation Module
   - Updates particle positions.
   - Maintains smooth animation.
   - Uses a 60 FPS display loop.

7. Reset Module
   - Clears existing fog particles.
   - Restores default slider values.
   - Resets the fog source position.

### 5. User Interface Components

- Application title.
- Theatre stage canvas.
- Fog source marker.
- Fog intensity slider.
- Fog spread slider.
- Start button.
- Pause button.
- Reset button.
- Source coordinate display.
- Fog particle counter.
- Application status indicator.

### 6. Application Workflow

1. Initialize the Pygame application.
2. Create the theatre stage.
3. Initialize the fog source.
4. Accept user input.
5. Generate fog particles.
6. Update particle positions.
7. Apply fog spread limitations.
8. Render the animated fog.
9. Display updated values.
10. Repeat until the application closes.

### 7. Testing

Test Case 1: Application Launch
Expected Result: The application opens successfully.

Test Case 2: Move Fog Source
Expected Result: The fog source moves according to mouse dragging.

Test Case 3: Adjust Intensity
Expected Result: Fog generation changes according to the selected intensity.

Test Case 4: Adjust Spread
Expected Result: Fog particles spread within the configured radius.

Test Case 5: Pause
Expected Result: New fog particles stop generating.

Test Case 6: Reset
Expected Result: All settings return to their default values.

Test Case 7: Close Application
Expected Result: The application terminates without errors.

### 8. Limitations

- Fog is represented using animated graphical particles.
- The application does not connect to physical fog equipment.
- Fog movement is a simplified visual simulation.
- No external API or database is required.

### 9. Conclusion

Stage Fog Spread Cartoon successfully demonstrates an interactive theatrical fog simulation using Python and Pygame.

The application provides movable fog sources, adjustable intensity, configurable spread radius, and real-time visual feedback.

It demonstrates basic game development, event handling, animation, graphical rendering, and interactive user interface development.
