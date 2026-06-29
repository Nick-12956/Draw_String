# Draw String

Draw String is a small Python GUI app for creating and converting color grids into a digit-based string format. You can draw on a square canvas, switch colors, export the canvas as text digits, and rebuild an image from the same encoded string.

## Features

- Paint on a resizable grid-based canvas.
- Choose from a fixed color palette.
- Switch between light, dark, and system themes.
- Convert the current canvas image into a numeric string.
- Recreate a canvas from a previously saved numeric string.
- Clear the canvas at any time.
- Use fill mode to flood all connected squares of the same color.
- Save the current canvas as a PNG image.

## How It Works

The app stores the canvas as a grid of color values. Each color is mapped to a single digit, and the complete grid is converted into one long string.

The string format is:

- The first digits describe the grid size.
- The remaining digits describe the color of each square in row-major order.

This makes it possible to copy the drawing as text and later restore the same image from that text.

## Requirements

- Python 3
- `customtkinter`
- `numpy`
- `Pillow`
- `pyautogui`

The standard `tkinter` module is also used.

## Run

### 1. Source code version

1. Install the required packages.
2. Run the main file:

```bash
python draw_string.py
```

### 2. Releases version

1. Install the zip folder from the Releases.
2. Unzip it and open it.
3. Run the application file -> draw_string.exe (for windows)

## Usage

1. Open the app and choose a mode from the main menu.
2. Set the canvas size if needed.
3. Draw using the palette on the right.
4. Use **Convert to Digits** to copy the canvas as text.
5. Paste a valid digit string into **Numbers => Image** to restore a drawing.
6. Use **Save as Image** to export the canvas to your Downloads folder as `canvas_image.png`.

## Notes

- The numeric string must match the expected format, or the app will reject it.
- Saved images are written to the user’s Downloads folder.
- This repository contains several unrelated mini-projects, but this README documents the Draw String app only.
