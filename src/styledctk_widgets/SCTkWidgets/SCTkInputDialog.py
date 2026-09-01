import customtkinter as CTK
import  styledctk_widgets.SCTkDB.DBUtils.ThemeValues as TV
import logging 



class SCTkInputDialog(CTK.CTkInputDialog):
    def __init__(self, master=None,theme=-1,style=-1,  **kwargs,):      
        fcv = False 
        tcv=False
        if "text_color" in kwargs.keys():
            tc = kwargs["text_color"] 
            tcv=True
            del kwargs["text_color"]
        if "fg_color" in kwargs.keys():
            fc = kwargs["fg_color"]
            fcv=True
            del kwargs["fg_color"]
        super().__init__(master, **kwargs)
        self.style=style                           
        self.theme=theme
        if fcv:
            kwargs.update({"fg_color":fc})
        if tcv: 
            kwargs.update({"text_color":tc})
        self.additional = kwargs
        if theme==-1:
            self.theme = TV.app_theme
        if style==-1:
            self.style = TV.app_style
        self.themevalues = TV.recupThemeValues(self.theme,self.style,"inputdialog")
        
        self.keys_match = {
            "text_color":"_text_color",
            "entry_text_color":"_entry_text_color",
            "button_text_color":"_button_text_color",
            "entry_fg_color":"_entry_fg_color",
            "button_fg_color":"_button_fg_color",
            "fg_color":"_fg_color",
            "entry_border_color":"_entry_border_color",
            "button_hover_color":"_button_hover_color",
            "text":"_text",
            "title":"_title",
            "font": "_font",
            "bg_color":"_bg_color",
        }
        self.init_config()
        self.additional_config()

     
    


    def configure(self, **kwargs):
        # if "_text_color" in kwargs.keys():
        #     logging.debug("I am handling text color in configure")
        #     del kwargs["_text_color"]
        for key, value in kwargs.items():
            self.__setattr__(self.keys_match[key], value)

        self.__class__.mro()[2].configure(self, fg_color=self._fg_color)
        

        
        
        
        
        
        self.title(self._title)
        
    def init_config(self):
        # if "_text_color" in self.themevalues.keys():
        #     logging.debug("I am handling text color in init config")
        #     del self.themevalues["_text_color"]     
          
        self.configure(**self.themevalues)

            
            
    def additional_config(self):      
        # if "_text_color" in self.additional.keys():
        #     logging.debut("I am handling text_color in additional config")
        #     del self.additional["_text_color"]    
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
    def launch(theme,style):
        dialog = SCTkInputDialog(theme=theme, style=style,   )   
     
        result = dialog.get_input()
        
    main_window = CTK.CTk()
    main_window.title("Entry Templates")
    main_window.geometry("1250x320+25+50")
    main_window.configure(bg="#262626")
    the_widgets=[[]]
    
#this is a comment    
    
            # id = SCTkInputDialog(theme=i, style=j,force_style=True, force_theme=True)
    widget = CTK.CTkButton(main_window,text="Theme "+str(theme)+" Style "+str(style), command=lambda t=theme, s=style: launch(t,s))            
    widget.grid(row=0, column=0, padx=10, pady=20)
    the_widgets[0].append(widget)        
    the_widgets.append([])    
        
    main_window.mainloop()


if __name__ == "__main__":
   main()