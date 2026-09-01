import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV

class SCTkSlider(CTK.CTkSlider):
    def __init__(self, master=None,theme=-1,style=-1,  **kwargs,):
        super().__init__(master, **kwargs)
        self.style=style
        self.theme=theme
        self.additional = kwargs
        if theme==-1:
            self.theme = TV.app_theme
        if style==-1:
            self.style = TV.app_style
        self.themevalues = TV.recupThemeValues(self.theme,self.style,"slider")
        self.init_config()
        self.additional_config()
        
    def init_config(self):
        if "orientation" in self.themevalues.keys():
                    self._orientation=self.themevalues["orientation"]
                    del self.themevalues["orientation"]
                    if (self._orientation=="vertical"):
                        if "height" in self.themevalues.keys():
                            h=self.themevalues["height"]
                        else:
                            h=200
                        if "width" in self.themevalues.keys():
                            w=self.themevalues["width"]
                        else:
                            w =16
                        if w>h:
                            self.themevalues["height"]=w
                            self.themevalues["width"]=h
                        else:
                            self.themevalues["height"]=h
                            self.themevalues["width"]=w      
                            
                            
                    if (self._orientation=="horizontal"):
                        if "height" in self.themevalues.keys():
                            h=self.themevalues["height"]
                        else:
                            h=16
                        if "width" in self.themevalues.keys():
                            w=self.themevalues["width"]
                        else:
                            w =200
                        if w<h:
                            self.themevalues["height"]=w
                            self.themevalues["width"]=h
                        else:
                            self.themevalues["height"]=h
                            self.themevalues["width"]=w          
        
        
        self.configure(**self.themevalues)

            
            
    def additional_config(self):
        if "orientation" in self.additional.keys():
            self._orientation=self.additional["orientation"]
            del self.additional["orientation"]
            if (self._orientation=="vertical"):
                if "height" in self.additional.keys():
                    h=self.additional["height"]
                else:
                    h=200
                if "width" in self.additional.keys():
                    w=self.additional["width"]
                else:
                    w =16
                if w>h:
                    self.additional["height"]=w
                    self.additional["width"]=h
                else:
                    self.additional["height"]=h
                    self.additional["width"]=w      
                    
                    
            if (self._orientation=="horizontal"):
                if "height" in self.additional.keys():
                    h=self.additional["height"]
                else:
                    h=16
                if "width" in self.additional.keys():
                    w=self.additional["width"]
                else:
                    w =200
                if w<h:
                    self.additional["height"]=w
                    self.additional["width"]=h
                else:
                    self.additional["height"]=h
                    self.additional["width"]=w        
                            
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
    main_window.geometry("980x320+200+50")
    main_window.configure(bg="#262626")
    the_widgets=[[]]
    
#this is a comment

    
    
    widget = SCTkSlider(main_window,theme=theme,style=style,orientation="horizontal")
    widget.grid(row=0, column=0, padx=10, pady=20)
    the_widgets[0].append(widget)        
    the_widgets.append([])     
    main_window.mainloop()


if __name__ == "__main__":
   main()