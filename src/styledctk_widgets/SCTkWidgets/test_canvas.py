import tkinter as tk

root = tk.Tk()
root.title("Canvas create_window Example")

# Create a canvas
canvas = tk.Canvas(root, height=200, width=300, background="lightblue")
canvas.pack(fill=tk.BOTH, expand=True)

# Create a frame (the widget to be embedded)
frame = tk.Frame(canvas, bg="red")

# Add a button inside the frame
button = tk.Button(frame, text="Click Me Inside Canvas")
button.pack(padx=10, pady=10)

# Add the frame to the canvas using create_window
# Position the top-left corner (anchor="nw") of the frame at canvas coordinates (50, 50)
canvas.create_window(50, 50, window=frame, anchor=tk.NW)

# Start the Tkinter event loop
root.mainloop()

