import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV

class SCTkTextbox(CTK.CTkTextbox):
    def __init__(self, master=None,theme=-1,style=-1,  **kwargs,):
        super().__init__(master, **kwargs)
        self.style=style
        self.theme=theme
        self.additional = kwargs
        if theme==-1:
            self.theme = TV.app_theme
        if style==-1:
            self.style = TV.app_style
        self.themevalues = TV.recupThemeValues(self.theme,self.style,"textbox")
        self.init_config()
        self.additional_config()
        
    def init_config(self):
        self.configure(**self.themevalues)

            
            
    def additional_config(self):
        if "activate_scrollbars" in self.additional.keys():
            self._scrollbars_activated =self.additional["activate_scrollbars"]
            del self.additional["activate_scrollbars"]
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
    main_window.geometry("980x340+200+50")
    main_window.configure(bg="#262626")
    the_widgets=[[]]
    
#this is a comment

    
    
    widget = SCTkTextbox(main_window,theme=theme, style=style, )
          
    widget.grid(row=0, column=0, padx=10, pady=20)
    the_widgets[0].append(widget)        
    the_widgets.append([])     
    main_window.mainloop()


if __name__ == "__main__":
   main()