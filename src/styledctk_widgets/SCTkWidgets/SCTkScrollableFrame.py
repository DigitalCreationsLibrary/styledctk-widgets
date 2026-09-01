import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV


class SCTkScrollableFrame(CTK.CTkScrollableFrame):
    def __init__(self, master=None,theme=-1,style=-1,  **kwargs):
        super().__init__(master, **kwargs)
        self.style=style
        self.theme=theme
        self.additional = kwargs
        if theme==-1:
            self.theme = TV.app_theme
        if style==-1:
            self.style = TV.app_style
        self.themevalues = TV.recupThemeValues(self.theme,self.style,"scrollableframe")
        self.init_config()
        self.additional_config()
        
    def init_config(self):
        if "orientation" in self.themevalues.keys():
            val_orientation =self.themevalues["orientation"]            
            del self.themevalues["orientation"]

            if "orientation" not in self.additional.keys():
                self._orientation=val_orientation
                self._scrollbar._orientation=val_orientation
                if (self._orientation=="horizontal"):
                            self._scrollbar._orientation="horizontal"
                            self._scrollbar.configure(width=200, height=16)
                if (self._orientation=="vertical"):  
                            self._scrollbar._orientation="vertical"
                            self._scrollbar.configure(width=16, height=200)
                    

        self.configure(**self.themevalues)
        

            
            
    def additional_config(self):     
        if "orientation" in self.additional.keys():
            self._orientation=self.additional["orientation"]
            self._scrollbar._orientation=self.additional["orientation"]
            del self.additional["orientation"]
            if (self._orientation=="horizontal"):
                         self._scrollbar._orientation="horizontal"
                         self._scrollbar.configure(width=200, height=16)
            if (self._orientation=="vertical"):  
                        self._scrollbar._orientation="vertical"
                        self._scrollbar.configure(width=16, height=200)        
            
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
    main_window.title("Testing SCTkScrollableFrame")
    main_window.geometry("980x320+200+50")
    main_window.configure(bg="#262626")
    main_window.configure(bg="red")
    the_widgets=[[]]

    
    # tab_view = CTK.CTkTabview(main_window)
    # tab_view.pack()
    
    # tab_view.add("Theme "+str(theme))
    widget =  SCTkScrollableFrame(main_window,theme=theme, style=style,height=200, orientation="vertical")
            
    widget.grid(row=0, column=0, padx=10, pady=20)
          
    the_widgets[0].append(widget)        
    the_widgets.append([])     
        
    # tab_view.set("Theme "+str(theme))
    main_window.mainloop()



    # sf= SCTkScrollableFrame(main_window,theme=1, style=0,force_style=True, force_theme=True,height=200, orientation="vertical")
    # sf.grid(row=0, column=0, padx=10, pady=20)  
    # main_window.mainloop()



if __name__ == "__main__":
   main()