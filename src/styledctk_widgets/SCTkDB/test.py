# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "customtkinter",
#  "styledctk-widgets"
# ]
# ///


# import customtkinter

# # Function to get the current selection and print it
# def get_selection():
#     # 'selected_option' holds the string value of the selected radio button
#     print(f"The selected option is: {selected_option.get()}")

# # --- Setup the main window ---
# app = customtkinter.CTk()
# app.title("CTkRadioButton Example")
# app.geometry("300x200")

# # --- Control Variable ---
# # The CTkRadioButton widgets must share the same control variable.
# # We use a StringVar to store the selection.
# selected_option = customtkinter.StringVar(value="None Selected")

# # --- Radio Button 1 ---
# radiobutton_1 = customtkinter.CTkRadioButton(
#     master=app,
#     text="Option A",
#     variable=selected_option,  # Link to the shared variable
#     value="A",                 # The value this button sets when selected
#     command=get_selection      # Optional: Call the function immediately on click
# )
# radiobutton_1.pack(pady=10)

# # --- Radio Button 2 ---
# radiobutton_2 = customtkinter.CTkRadioButton(
#     master=app,
#     text="Option B",
#     variable=selected_option,  # Link to the shared variable
#     value="B",                 # The value this button sets when selected
#     command=get_selection      # Optional: Call the function immediately on click
# )
# radiobutton_2.pack(pady=10)

# # --- Button to check selection (Optional) ---
# # This button demonstrates getting the value separately
# check_button = customtkinter.CTkButton(
#     master=app,
#     text="Check Selection",
#     command=get_selection
# )
# check_button.pack(pady=20)

# # --- Run the application ---
# app.mainloop()


def teststuff():
    import customtkinter
    import tkinter as tk

    import styledctk_widgets.SCTkWidgets.SCTkScrollbar as ssb
    app = customtkinter.CTk()
    app.title("CTkScrollbar Example")
    app.geometry("400x300")

    # Configure grid to allow the textbox to expand
    app.grid_rowconfigure(0, weight=1)
    app.grid_columnconfigure(0, weight=1)

    # 1. Create a CTkTextbox and disable its built-in scrollbar
    tk_textbox = customtkinter.CTkTextbox(app, activate_scrollbars=False)
    tk_textbox.grid(row=0, column=0, sticky="nsew", padx=(10, 0), pady=10)

    # Add some content to make the textbox scrollable
    for i in range(50):
        tk_textbox.insert(tk.END, f"Line number {i+1}\n")

    # 2. Create the CTkScrollbar
    # The 'command' argument specifies the function to call when the scrollbar is moved,
    # which is the textbox's 'yview' method for vertical scrolling.
    ctk_textbox_scrollbar =  ssb(app, theme=3, style=0,command=tk_textbox.yview, )


    ctk_textbox_scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 10), pady=10)
  
    # 3. Connect the textbox scroll event to the CTk scrollbar
    # The 'yscrollcommand' of the textbox is set to the scrollbar's 'set' method.
    tk_textbox.configure(yscrollcommand=ctk_textbox_scrollbar.set)

    # Start the application main loop
    app.mainloop()