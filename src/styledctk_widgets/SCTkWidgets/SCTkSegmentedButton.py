import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV

class SCTkSegmentedButton(CTK.CTkSegmentedButton):
    def __init__(self, master=None,theme=-1,style=-1,  **kwargs,):
        super().__init__(master, **kwargs)
        self.style=style
        self.theme=theme
        self.additional = kwargs
        if theme==-1:
            self.theme = TV.app_theme
        if style==-1:
            self.style = TV.app_style
        self.themevalues = TV.recupThemeValues(self.theme,self.style,"segmentedbutton")
        self.init_config()
        self.additional_config()
        
    def init_config(self):
        self.configure(**self.themevalues)

            
            
    def additional_config(self):
        self.configure(**self.additional)

    
  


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
    main_window = CTK.CTk()
    main_window.title("Entry Templates")
    main_window.geometry("1250x320+25+50")
    main_window.configure(bg="#262626")
    the_wdigets=[[]]
    
#this is a comment

    
    widget = SCTkSegmentedButton(main_window,theme=theme, style=style,values=["Value 1","Value 2"] )
    widget.set("Value 1")
    widget.grid(row=0, column=0, padx=10, pady=20)
    the_wdigets[0].append(widget)
    the_wdigets.append([])    
    main_window.mainloop()


if __name__ == "__main__":
   main()