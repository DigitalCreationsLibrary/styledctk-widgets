import customtkinter as ctk
class MessageBox():
    def __init__(self):
        self.answer = False

   
        
       
    def __call__(self,message="Do You Really Wan To Do That ?", submessage="", ask=True):
         
        self.message = message
        self.submessage = submessage
        self.win= ctk.CTkToplevel()
        self.win.geometry("500x200+500+200")
        self.win.title("")
        panel_msg = ctk.CTkFrame(self.win,fg_color="transparent", width = 200, height=50)
        # panel_msg.pack_propagate(False)
        panel_msg.pack(padx=20,pady=20)
        panel_buttons = ctk.CTkFrame(self.win,fg_color="transparent", width=500, height=80)
        # panel_buttons.pack_propagate(False)
        panel_buttons.pack(padx=10,pady=10)        
        self.label = ctk.CTkLabel(panel_msg,text=message,font=("MuseoModerno",18,"bold"))
        self.label.pack(padx=10, pady=10)
        self.label2 = ctk.CTkLabel(panel_msg,text=submessage,font=("MuseoModerno",16,"normal"), wraplength=350)
        if submessage:            
            self.win.geometry("500x250+500+200")
            self.label2.pack(padx=10, pady=10)
        if ask:
            self.cancbut = ctk.CTkButton(panel_buttons, text="✖️No",hover_color="#87c7e7", fg_color="#8ccff0", text_color="#003546", font=("MuseoModerno",14,"bold"), width=150, height=35, command=self.win.destroy)
            self.cancbut.grid(row=0, column=0, padx=20,pady=10, sticky="w")        
            self.okbut = ctk.CTkButton(panel_buttons, text="✔️Yes",hover_color="#e9a6d3", fg_color="#f6b2df", text_color="#4f1e43", font=("MuseoModerno",14,"bold"), width=150, height=35,  command =self.confirm)
            self.okbut.grid(row=0, column=1, padx=20,pady=10, sticky="e")
            self.win.grab_set()
            self.win.wait_window() 
            return self.answer
        else:
            self.closebut = ctk.CTkButton(panel_buttons, text="Close",fg_color="#8ccff0", text_color="#003546", font=("MuseoModerno",14,"bold"),hover_color="#87c7e7", width=150, height=35,
             command =self.win.destroy)
            self.closebut.grid(row=0, column=1, padx=20,pady=10, sticky="e")
            self.win.grab_set()
            self.win.wait_window() 
    
        
    def confirm(self):
        self.answer= True
        self.win.destroy()
        
        