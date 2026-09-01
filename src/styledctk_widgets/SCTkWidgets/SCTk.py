import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV
import styledctk_widgets.SCTkWidgets.SCTkButton as SCTkButton

from termcolor import cprint 
class SCTk(CTK.CTk):
    def __init__(self, master=None,theme=0,style=0, **kwargs):
        super().__init__(master, )
        self.configure( **kwargs)
        self.style=style
        self.theme=theme
        TV.setTheme(theme,style)
 


def main(theme, style):
    
    try:
        theme=int(theme)
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return
    
    try:
        style=int(style)   
        
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return
    main_window = SCTk(theme=theme, style=style)
    main_window.title("Themed Window")
    main_window.geometry("980x320+200+50")
    main_window.configure(bg="#262626")
    
    button = SCTkButton.SCTkButton(main_window,)
    button.grid(row=0, column=0, padx=10, pady=20)
    main_window.mainloop()


if __name__ == "__main__":
   main()