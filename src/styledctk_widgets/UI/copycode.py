import customtkinter as ctk
from styledctk_widgets.COMM  import MessageBox


class CopyCode():
    def __init__(self):
        self.answer = False

       
    def __call__(self,widget="ctkbutton", code=""):
         
        self.widget =widget
        self.code = code
        self.copied_code = code
        self.win= ctk.CTkToplevel()

        self.win.geometry("800x600+400+20")
        self.win.title("")

        self.win.configure(fg_color="#121318")
       
        message_frame = ctk.CTkFrame(self.win,fg_color="transparent", width = 200, height=50)
        message_frame.pack(padx=10,pady=10)
        self.label = ctk.CTkLabel(message_frame,text="Configuration code for "+widget+" widget:",font=("MuseoModerno",18,"bold"))
        self.label.pack(padx=10, pady=5)
   

        codeframe = ctk.CTkFrame(self.win,fg_color="transparent", width=680, height=420)
        codeframe.pack(padx=10,pady=5)

        code_text = ctk.CTkTextbox(codeframe, width=680, height=420, font=("Courier New", 18,"bold"), fg_color="#303446",wrap="none")
        code_text.pack(pady=10)
        code_text.insert("0.0", self.code)

        self.colorize(code,code_text)

        buttonframe = ctk.CTkFrame(self.win,fg_color="transparent", width=680, height=40)
        buttonframe.pack(padx=10,pady=10)

        buttonframe.pack_propagate(False)


        self.closebut = ctk.CTkButton(buttonframe, text="Close",fg_color="#8ccff0", text_color="#003546", font=("MuseoModerno",14,"bold"),hover_color="#87c7e7",  command =self.win.destroy)
        self.closebut.pack(padx=20,pady=5, side="left")        


        copy_button = ctk.CTkButton(buttonframe, text="Copy", hover_color="#e9a6d3", fg_color="#f6b2df", text_color="#4f1e43", font=("MuseoModerno",14,"bold"), command=lambda:self.copy_to_clipboard(text_box=code_text))
        copy_button.pack(padx=20,pady=5, side="right") 


        
        code_text.configure(state="disabled")  # Make the textbox read-only

        self.win.grab_set()
        self.win.wait_window() 


        return self.copied_code


    def copy_to_clipboard(self, text_box):

        self.win.clipboard_clear()
        the_code = text_box.get("1.0", "end")
        self.win.clipboard_append(the_code)
        self.win.update()  # Required to finalize the clipboard modification

        text_from_clipboard = self.win.clipboard_get()
        self.copied_code = text_from_clipboard
        mb= MessageBox()
        mb("Code copied to clipboard!", "You can now paste it anywhere you want.", ask=False)

    def colorize(self, code,text_box):

        text_box.tag_config("red", foreground="#FF52BF")
        text_box.tag_config("purple",foreground="#C982F5")
        text_box.tag_config("blue",foreground="#1ECBD5")
        text_box.tag_config("light_blue",foreground="#ACDFEF")
        text_box.tag_config("yellow",foreground="#FFE261")
        text_box.tag_config("lavender",foreground="#B4A8C8")
        text_box.tag_config("green",foreground="#3FEABF")

        # Split the code into lines
        lines = code.splitlines()

        # Create a new list to hold the colorized lines
        wn=lines[0].split(".",1)[0]
        conf=lines[0].split(".",1)[1].split("(",1)[0]
        
        text_box.tag_add("lavender", f"1.{len(wn)}", f"1.{len(wn)+1}")  
        text_box.tag_add("red", f"1.{len(wn)+1}", f"1.{len(wn)+len(conf)+1}")  
        text_box.tag_add("yellow", f"1.{len(wn)+len(conf)+1}", f"1.{len(wn)+len(conf)+2}")  
        text_box.tag_add("yellow", f"{len(lines)}.0", f"{len(lines)}.1")
        line_index = 2
        for line in lines[1:-1]:
            length =len(line.split("=")[0])
            text_box.tag_add("blue", f"{line_index}.0", f"{line_index}.{length+1}")  # Colorize the key
            value = line.split("=",1)[1].strip(", \n")
            exact_value = value[0:-1]
            type = value[-1]
            length_value = len(exact_value)

            text_box.tag_add("green", f"{line_index}.{length}", f"{line_index}.{length+1}")     
            text_box.delete(f"{line_index}.{length+1+length_value}", f"{line_index}.{length+1+length_value+1}")

            text_box.tag_add("lavender", f"{line_index}.{length+length_value+1}", f"{line_index}.{length+2+length_value}")            
            match (type):
                case "b":                 
                    text_box.tag_add("yellow", f"{line_index}.{length+1}", f"{line_index}.{length+1+length_value}")
                case "n":                 
                    text_box.tag_add("purple", f"{line_index}.{length+1}", f"{line_index}.{length+1+length_value}")
                case "s":                 
                    text_box.tag_add("light_blue", f"{line_index}.{length+1}", f"{line_index}.{length+1+length_value}")
                case "l" | "t":                 
                    text_box.tag_add("purple", f"{line_index}.{length+1}", f"{line_index}.{length+2}")
                    text_box.tag_add("purple", f"{line_index}.{length+length_value}", f"{line_index}.{length+1+length_value}")
            
 

            line_index += 1


            







        
