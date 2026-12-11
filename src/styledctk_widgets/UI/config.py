
import customtkinter as ctk
import json
import importlib
import copy
import os
import sys
import tkinter as tk
from PIL import ImageTk

from styledctk_widgets.SCTkDB.DBUtils import ThemeValues as TV
from styledctk_widgets.SCTkDB.DBUtils.ThemeValues import  get_me_my_new_theme_values as gtv

from styledctk_widgets.SCTkDB.DBUtils.ThemeValues import  set_me_my_new_theme_value as stv

from styledctk_widgets.SCTkDB.DBUtils.ThemeValues import  set_new_mapping 

from styledctk_widgets.SCTkDB.DBUtils.ThemeValues import data as the_data

import logging
from styledctk_widgets.COMM  import MessageBox
from styledctk_widgets.UI.copycode import CopyCode

my_register = None


logging.basicConfig(level=logging.DEBUG)

logging.disable(logging.NOTSET)


       

class the_register_class():
    def __init__(self):
        self.themes_data= TV.recupAllThemes()
        self.mapping = self.themes_data[3]
        # self.theme_name = themes_data[0]["themes"][0]["theme_name"]

        self.num_themes = self.themes_data[0]["num_themes"]
        self.theme_names = []
        for i in self.themes_data[0]["themes"].keys():
            theme_name_l = self.themes_data[0]["themes"][i]["theme_name"]
            self.theme_names.append(theme_name_l)
        self.update_from_theme(0)
        self.right_pane= []
        self.left_pane = []
        self.the_widgets_map = self.themes_data[2]
        self.define_updatables_mapping()
        self.define_input_dialog_keys()
        self.theme_deletion=False
        self.deleted_themes_ids=[]
        self.deleted_themes_data=[{},{}]
        
    def define_input_dialog_keys(self):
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
    def update_theme_data(self,):

        self.num_themes = self.themes_data[0]["num_themes"]
        self.theme_names = []
        for i in self.themes_data[0]["themes"].keys():
            theme_name_l = self.themes_data[0]["themes"][i]["theme_name"]
            self.theme_names.append(theme_name_l)
        self.left_pane[0].configure(values=self.theme_names)
        
    def save_this_theme(self):        
        preview_widget(1)
        if self.new_indicator:          
            
            TV.save_to_theme(self.new_theme_name, self.new_common, self.new_specific, self.selected_theme_ind, self.selected_style, self.selected_widget)
            self.update_theme_data()
            mb = MessageBox()
            mb("The Theme is Saved.","The Theme '"+self.new_theme_name+"' Has been Succesfully Saved",ask=False)
            
    def check_existing_name(self,new_them_name):
        return not new_them_name in self.theme_names 
        
        
    def save_new_theme(self):
        #TODO
        #[ ] COMMENT out preview widget and see if it still works

               
        self.error_label_json.configure(text="") 
        self.error_label_preview.configure(text="") 
        preview_widget(1)
        
        if self.new_indicator:            
            if self.check_existing_name(self.new_theme_name):
                   if self.new_theme_name:
                        # preview_widget(1)
                        TV.save_to_new_theme(self.new_theme_name, self.new_common, self.new_specific, self.selected_theme_ind, self.selected_style, self.selected_widget)
                        self.update_theme_data()
                        mb = MessageBox()
                        mb("The Theme is Created.","The Theme '"+self.new_theme_name+"' Has been Succesfully Created",ask=False)
                   else:
                       self.error_label_json.configure(text="You Must Specify A Name")
                       self.error_label_preview.configure(text="You Must Specify\n A Name")
                    
            else:
                   self.error_label_json.configure(text="This Theme Name Already Exist!")
                   self.error_label_preview.configure(text="This Theme Name\n Already Exist!")
               

      
    def delete_theme_file_data(self):
        TV.delete_these_themes(self.deleted_themes_ids, self.deleted_themes_data)  
        self.theme_deletion = False
        self.deleted_themes_ids = []
        
    
    def get_new_values(self,style, widget, theme):

        self.error_label_json.configure(text="")
        self.error_label_preview.configure(text="")
        common = self.common_properties_widget.get(0.0,"end")
        specific = self.specific_properties_widget.get(0.0,"end")
        theme_name = self.theme_name_widget.get()
        values,indicator = TV.recup_these_values(common, specific, style,widget,theme)
        if not indicator:
            self.error_label_json.configure(text="The Json Text\n Is Mal Formed")
            self.error_label_preview.configure(text="The Json Text\n Is Mal Formed")            
            self.new_indicator = indicator
          
        else:    
            self.new_common=json.loads(common)
            self.new_specific =  json.loads(specific)[str(self.selected_style)]
            self.new_indicator = indicator
            self.new_theme_name = theme_name
        return [values,indicator]
    
    
    def update_from_theme(self, theme_ind):
        
      
        
        theme_id  = self.mapping["inds"][theme_ind]

        self.num_styles = self.themes_data[0]["themes"][theme_id]["num_styles"]
        self.style_names = ["Style "+str(i) for i in range(self.num_styles)]
        self.widget_names = list(self.themes_data[1][theme_ind].keys())
        self.num_widgets = len(self.themes_data[1][theme_ind].keys())   
        self.selected_style = 0 
        self.selected_style_str = "Style 0"
        self.selected_widget_ind = 0
        self.selected_widget = self.widget_names[0]
        self.selected_theme = self.theme_names[theme_ind]
        self.selected_theme_ind = theme_ind
        self.common_properties= self.themes_data[1][theme_ind][self.selected_widget]["common"]
        values = self.themes_data[1][theme_ind][self.selected_widget]["specific"]
        filtered_values = {key: value for key, value in values.items() if key == str(self.selected_style)}
        self.specific_properties=  filtered_values
        self.the_map = {"button","CTkButton"}

        
    def configure_input_dialog(self,widg,the_values):
        fcv = False 
        tcv=False
        if "text_color" in the_values.keys():
            tc = the_values["text_color"] 
            tcv=True
            del the_values["text_color"]
        if "fg_color" in the_values.keys():
            fc = the_values["fg_color"]
            fcv=True
            del the_values["fg_color"]
        if fcv:
            the_values.update({"fg_color":fc})
        if tcv: 
            the_values.update({"text_color":tc})
        for key, value in the_values.items():
            widg.__setattr__(self.keys_match[key], value)
            

        widg.__class__.mro()[1].configure(widg, fg_color=widg._fg_color)

    def display_code(self,the_values,type,my_widget):
        global my_register
        # widget_name =my_widget.__str__().split('.')[-1][1:-1]

        widget_name="ctk"+my_register.selected_widget

        code=self.prepare_code(widget_name,the_values)
        self.display_cwindow(widget_name,code)

    def prepare_code(self,widget_name,the_values):
        code = f"{widget_name}.configure(\n"
        for key, value in the_values.items():
            if isinstance(value, str):
                code += f"{key}='{value}'s, \n"
            elif isinstance(value, bool):
                code += f"{key}={value}b, \n"
            elif isinstance(value, (int, float)):
                code += f"{key}={value}n, \n"
            elif isinstance(value, (list)):
                code += f"{key}={value}l, \n"
            elif isinstance(value, (tuple)):
                code += f"{key}={value}t, \n"

        code = code.rstrip(', ') 
        code += ")"
        return code

    def display_cwindow(self,widget_name,code):
        cc= self.copy_code = CopyCode()   
        the_code= cc(widget_name, code)

        
   
    def configure_this(self,the_values,type,my_widget):
        self.error_label_preview.configure(text="")
        self.error_label_json.configure(text="")
        try:
            match type :
                case 1 : 
                        my_widget.configure(**the_values)
                case 3:
                        my_widget.configure(**the_values)
                case 2: 
                    my_widget.invoke()
                case 4:
                    if "orientation" in the_values.keys():
                                my_widget._orientation=the_values["orientation"]
                                del the_values["orientation"]
                                if (my_widget._orientation=="vertical"):
                                    if "height" in the_values.keys():
                                                h=the_values["height"]
                                    else:
                                                h = 200
                                    if "width" in the_values.keys():
                                                w=the_values["width"]
                                    else:
                                                w = 16
                                    if w>h:
                                                the_values["height"]=w
                                                the_values["width"]=h
                                    else:
                                                the_values["height"]=h
                                                the_values["width"]=w
              
                                if (my_widget._orientation=="horizontal"):
                                            if "height" in the_values.keys():
                                                h=the_values["height"]
                                            else:
                                                h = 16
                                            if "width" in the_values.keys():
                                                w=the_values["width"]
                                            else:
                                                w = 200
                                            if w<h:
                                                the_values["height"]=w
                                                the_values["width"]=h
                                            else:
                                                the_values["height"]=h
                                                the_values["width"]=w
                    my_widget.configure(**the_values)
                case 5:
                     if "orientation" in the_values.keys():
                                my_widget._orientation=the_values["orientation"]
                                del the_values["orientation"]
                                if (my_widget._orientation=="vertical"):
                                    if "height" in the_values.keys():
                                        h=the_values["height"]
                                    else:
                                        h = 150
                                    if "width" in the_values.keys():
                                        w=the_values["width"]
                                    else:
                                        w = 10
                                    if w>h:
                                        the_values["height"]=w
                                        the_values["width"]=h
                                    else:
                                        the_values["height"]=h
                                        the_values["width"]=w
      
                                if (my_widget._orientation=="horizontal"):
                                    if "height" in the_values.keys():
                                        h=the_values["height"]
                                    else:
                                        h = 10
                                    if "width" in the_values.keys():
                                        w=the_values["width"]
                                    else:
                                        w = 150
                                    if w<h:
                                        the_values["height"]=w
                                        the_values["width"]=h
                                    else:
                                        the_values["height"]=h
                                        the_values["width"]=w
                     my_widget.configure(**the_values)
                case 6:
                     if "orientation" in the_values.keys():
                                my_widget._orientation=the_values["orientation"]
                                my_widget._scrollbar._orientation=the_values["orientation"]

                                del the_values["orientation"]
                                if (my_widget._orientation=="horizontal"):
                      
                                    my_widget._scrollbar._orientation="horizontal"
                              
                                    my_widget._scrollbar.configure(width=200, height=16)
                                if (my_widget._orientation=="vertical"):  
                                    my_widget._scrollbar._orientation="vertical"
                       
                                    my_widget._scrollbar.configure(width=16, height=200)
                                    
                                    
                                    
                                                           
                     my_widget.configure(**the_values)
                case 7: 
                    if "hover" in the_values.keys():
                        if the_values["hover"]==1:
                            my_widget._hover=True
                        if the_values["hover"]==0:
                             my_widget._hover=False
                        
                        del the_values["hover"]
                    
                    
                    my_widget.configure(**the_values)
                case 8:
                        my_widget.configure(**the_values)
                        my_widget.linkedW.configure(**the_values)
                        # my_widget.linkedW.grid(pady=80,padx=20,sticky="n", columnspan=2)
    
                case _ : print("not yet")                
        except:
            self.error_label_preview.configure(text="Incorrect Properties")
            
            self.error_label_json.configure(text="Incorrect\n Properties")
            
            try:
                    if "fg_color" in the_values.keys():
                        my_widget.configure(fg_color=the_values["hover_color"])
                    
            except:
                    self.error_label_preview.configure(text="Incorrect Properties\n:fg_color")
                    self.error_label_json.configure(text="Incorrect Properties\n: fg_color")
                    my_widget.configure(fg_color="red")
        
   
        try:
            if "hover_color" in the_values.keys():
                self.error_label_preview.configure(fg_color=the_values["hover_color"])
            
        except:
            self.error_label_preview.configure(text="Incorrect Properties\n:Hover color")
            self.error_label_json.configure(text="Incorrect Properties\n:Hover color")

        
        if self.selected_widget =="checkbox"    :
            try:
                if "fg_color" in the_values.keys():
                    self.error_label_preview.configure(fg_color=the_values["fg_color"])
                
            except:
                self.error_label_preview.configure(text="Incorrect Properties\n:fg color")
                self.error_label_json.configure(text="Incorrect Properties\n:fg color")      
          
            try:
                if "checkmark_color" in the_values.keys():
                    self.error_label_preview.configure(fg_color=the_values["checkmark_color"])
                
            except:
                self.error_label_preview.configure(text="Incorrect Properties\n:checkmark color")
                self.error_label_json.configure(text="Incorrect Properties\n:checkmark color")                           
            
        try:
            if "button_hover_color" in the_values.keys():
                self.error_label_preview.configure(fg_color=the_values["button_hover_color"])
            
        except:
            self.error_label_preview.configure(text="Incorrect Properties\n:Button Hover color")
            self.error_label_json.configure(text="Incorrect Properties\n:Button Hover color")
        
        self.error_label_preview.configure(fg_color="transparent")

            
    def create_error_zone(self,error_zone):
        
        error_label_json = ctk.CTkLabel(error_zone,text="Error Label Json", fg_color="transparent", text_color="#EB5160",font=("MuseoModerno",11,"bold"))
        error_label_json.pack(side="left", padx=5)
        
        self.error_zone = error_zone
        self.error_label_json = error_label_json
        
        
            
    def create_display(self, left_pane):
            
            display_zone = ctk.CTkScrollableFrame(left_pane,fg_color="transparent", height=320,border_width=2, )
            display_zone.grid_propagate()
            display_zone.grid_columnconfigure(0, weight=1)
            display_zone.grid_rowconfigure(0, weight=1)
            

            error_label_preview = ctk.CTkLabel(display_zone,text="Error_label_preview", fg_color="transparent", text_color="#EB5160",font=("MuseoModerno",15,"bold"))
            error_label_preview.grid(row=0,column=0, sticky="nw",pady=5,padx=10)
    
            preview = ctk.CTkButton(display_zone,text="Preview", fg_color="#4f1e43", text_color="#e4e1e9", font=("MuseoModerno",14,"bold"), width=150, height=35,hover_color="#7f4a6e", border_width =5,border_color="#f6b2df",command=lambda:preview_widget(1))
            preview.grid(row=0,column=1, sticky="ne", pady=5,padx=5)
            self.display_zone=display_zone      

            code = ctk.CTkButton(display_zone,text="Export To Code", fg_color="#4f1e43", text_color="#e4e1e9", font=("MuseoModerno",14,"bold"), width=150, height=35,hover_color="#7f4a6e", border_width =2,border_color="#f6b2df",command=lambda:code_widget(1))
            code.grid(row=1,column=1, sticky="ne", pady=5,padx=5)
            self.display_zone=display_zone        
  
            
            self.error_label_preview = error_label_preview
            self.create_widgets()
            self.the_displayed = self.my_widgets[self.selected_widget]["object"]
            self.the_previous = self.my_widgets[self.selected_widget]["object"]
            
      
            


            
            return display_zone
    def define_updatables_mapping(self):
        self.updatables_mapping = {
            "theme_name": (0,"selected_theme","text","configure",("configure",[])),
            "style_name": (1,"selected_style_str","text","configure",("configure",[])),
                "theme_name_index": (2,"selected_theme_ind","text","configure",("configure",[])),
            "style_name_index": (3,"selected_style","text","configure",("configure",[])),
                "widget_name": (4,"selected_widget","text","configure",("configure",[])),
            "theme_name_ent": (5,"selected_theme_name","","insert",("delete",[0,"end"])),
            "common_properties": (6,"common_properties","","insert",("delete",[0.0,"end"])),
            "specific_properties":(7,"specific_properties","","insert",("delete",[0.0,"end"])),
            "list_themes":(0,"theme_names","values","configure",("configure",[])),
            "list_styles":(1,"style_names","values","configure",("configure",[])),
            "list_widgets":(2,"widget_names","values","configure",("configure",[])),
            "selected_theme_text":(0,"selected_theme","variable","configure",("configure",[])),
            "selected_style":(1,"selected_style","variable","configure",("configure",[])),
            "selected_widget":(2,"selected_widget","variable","configure",("configure",[])),
            
        }
    def prep_this_widget(self,widget):
        the_widget = widget["object"]
        the_type = widget["type"]
        match the_type:
            case 3:
                the_widget.add("Tab 1")
                the_widget.add("Tab 2")
                the_widget.add("Tab 3")
            case 2:
                def showme():
                    the_widget.widg = ctk.CTkInputDialog()
                    the_values,indicator=my_register.get_new_values(my_register.selected_style,my_register.selected_widget,my_register.selected_theme_ind)
                    self.configure_input_dialog(the_widget.widg,the_values)
                    res = the_widget.widg.get_input()
                
                the_widget.configure(command=showme, text="Show CTkInputDialog")
                the_widget.widg=None
            case 8:
                the_widget.linkedW = ctk.CTkRadioButton(self.display_zone)
                var = ctk.StringVar(value="option 1")
                the_widget.variable = var
                the_widget.configure(variable= var)
                the_widget.linkedW.configure(variable = var )
                
                
                
       
    
    def prep_widgets(self):
         for widget in self.my_widgets.values():
             self.prep_this_widget(widget)

        
    def create_widgets(self):


        values = self.the_widgets_map.values()
        keys = self.the_widgets_map.keys()
        self.my_widgets={}
        for widget,key in zip(values,keys):
            the_widget_cls =  getattr(ctk, widget["name"], None)
            the_widget = the_widget_cls(master=self.display_zone)
            the_widget.type = widget["type"]
            self.my_widgets.update({key:{"object":the_widget,"type":widget["type"]}})
        
        self.prep_widgets()
        
    # def create_this(self,widget_name):
    #     the_widget_name = self.the_map["widget_name"]
    #     the_widget= globals()[the_widget_name]()
    #     return the_widget
    def prep_paparmeter_run(self,ind,key,val,the_method,clear_method,clear_method_params):
        match ind:
            case 0|1|2|3|4:
                the_value={key:val}
                the_method(**the_value)
            case 5:
                the_value=val
                clear_method(*clear_method_params)
                the_method("0", the_value)
                
            case 6|7:
                the_value=val
                clear_method(*clear_method_params)
                the_method("0.0", the_value)

            
            

            
    def configure(self,attribute, value):
        setattr(self, attribute, value)
        
        
        

    def add_to_right_pane(self, widget):
        self.right_pane.append(widget)

        
    def add_to_left_pane(self, widget):
        self.left_pane.append(widget)
        
    def testing(self):
        logging.debug("It actually works. Its amazing!")

    def update_pane(self,value,name,pane):
        if name in self.updatables_mapping.keys(): 
    
            ind = self.updatables_mapping[name][0]
            key = self.updatables_mapping[name][2]  
            method = self.updatables_mapping[name][3]
            attribute_name = self.updatables_mapping[name][1]
            # self.configure(attribute_name, value)

    
            clear_method=getattr(pane[ind],self.updatables_mapping[name][4][0])
            clear_method_params=self.updatables_mapping[name][4][1]
            
            the_method=getattr(pane[ind],method)
            self.prep_paparmeter_run(ind,key,value,the_method,clear_method,clear_method_params)
            
    def add_new_widget(self,my_widget):
        my_widget.grid(pady=80,padx=20,sticky="n", columnspan=2)
        self.the_previous=my_widget
        self.the_displayed=my_widget
        type = self.the_displayed.type
        match type:
            case 8 : self.the_displayed.linkedW.grid(pady=20,padx=20,sticky="n", columnspan=2)
        
    def delete_previous_widget(self):
        self.the_previous.grid_remove()
        type = self.the_previous.type
        match type:
            case 8 : self.the_previous.linkedW.grid_remove()            
   
    def add_the_new_style(self, ):               
        new_style_ind = len(self.style_names)
        new_style_name = "Style "+str(new_style_ind)
        self.style_names.append(new_style_name)
        self.themes_data[0]["themes"][self.selected_theme_ind]["num_styles"]=new_style_ind +1
        #XXX: This is a Temporary fix
        
        the_actual_new_style = {"style_id":new_style_ind,"style_name":str(new_style_ind)}
        self.themes_data[0]["themes"][self.selected_theme_ind]["styles"].update({str(new_style_ind):copy.deepcopy((the_actual_new_style))})
 
        list_widgets= self.themes_data[1][self.selected_theme_ind].keys()
        for k in list_widgets:
            style_0 = copy.deepcopy(self.themes_data[1][self.selected_theme_ind][k]["specific"]["0"])
            self.themes_data[1][self.selected_theme_ind][k]["specific"].update({str(new_style_ind):style_0})          

        
        self.selected_style=new_style_ind
        self.selected_style_str = new_style_name
        
        
        thind = self.selected_theme_ind 
        widg = self.selected_widget    
        thstr = self.selected_theme
        
        styvar = ctk.StringVar(value=new_style_name)
        
        self.update_pane(self.style_names,"list_styles", self.left_pane)
        self.update_pane(styvar,"selected_style", self.left_pane)
        
       
        values = self.themes_data[1][thind][widg]["specific"]
        filtered_values = {key: value for key, value in values.items() if key   == str(self.selected_style)}    
        self.specific_properties =filtered_values    
        display_style_name(thstr)
        display_widget_specific_properties(self.selected_widget)
        preview_widget(1)
        
    def update_the_mapping(self, deleted_index, deleted_id):

       
        self.mapping={"inds":{}, "ids":{}}
        ind = 0
        for id in self.themes_data[0]["themes"].keys():
            self.mapping["inds"].update({ind:id})
            self.mapping["ids"].update({id:ind})
            
            ind=ind+1

    
        
        set_new_mapping(self.mapping)
 
        
    def delete_theme(self):

 

        selected_theme = self.selected_theme_ind
        
        my_register.theme_deletion=True
        self.num_themes = self.num_themes-1

    
        id_del  = self.mapping["inds"][selected_theme]

        register_data=self.themes_data[0]["themes"].pop(id_del, None)
        self.deleted_themes_ids.append(id_del)

        # del self.themes_data[0]["themes"][selected_theme]
        self.themes_data[0]["num_themes"]=self.num_themes 
    
        stv()    


          
        theme_data=self.themes_data[1].pop(selected_theme)
        # del self.themes_data[1][selected_theme]
        self.deleted_themes_data[0].update({id_del:register_data})   
        self.deleted_themes_data[1].update({selected_theme:theme_data})
        self.theme_names = []
        for i in self.themes_data[0]["themes"].keys():
            theme_name_l = self.themes_data[0]["themes"][i]["theme_name"]
            self.theme_names.append(theme_name_l)
            
        self.update_the_mapping(selected_theme, id_del)
        # self.mapping["inds"].pop(selected_theme)
        # self.mapping["ids"].pop(id_del)
        self.left_pane[0].configure(values=self.theme_names)
        self.selected_theme_ind=0
        self.selected_theme = self.theme_names[0]
        self.update_from_theme(0)
        theme_text = ctk.StringVar(value=self.selected_theme)
        self.update_pane(theme_text, "selected_theme_text", self.left_pane)
        display_theme_name(0)
        display_style_name(0)
        display_widget_name(0)
        display_widget_common_properties(0)
        display_widget_specific_properties(0) 
        reset_lists(0)   

        
        preview_widget(1)
        update_data()

        mb = MessageBox()
        mb("Theme Deleted!", ask=False)
    

  
    
def fill_left_bottom_pane(left_bottom_pane):
    left_bottom_pane.grid_propagate(False)
    left_bottom_pane.grid_rowconfigure(0, weight=1)
    left_bottom_pane.grid_columnconfigure(0, weight=1)
    
    close_button = ctk.CTkButton(left_bottom_pane, text="Close", fg_color="#8ccff0", text_color="#003546", font=("MuseoModerno",14,"bold"),hover_color="#87c7e7", width=150, height=35, command=left_bottom_pane.master.destroy)   
    

    close_button.grid(row=0, column=0, padx=20, pady=10, sticky="w")

def display_widget_common_properties(choice):
    global my_register
    the_values = json.dumps( my_register.common_properties,indent=2)
    my_register.update_pane(the_values, "common_properties", my_register.right_pane)
    
def display_widget_specific_properties(choice):    
    global my_register   
    the_values = json.dumps( my_register.specific_properties,indent=2)
    my_register.update_pane(the_values,"specific_properties", my_register.right_pane)   
    
def display_widget_name(choice):
    global my_register  
    my_register.update_pane(my_register.selected_widget, "widget_name", my_register.right_pane)
    my_register.the_displayed = my_register.my_widgets[my_register.selected_widget]

def display_style_name(choice):
    global my_register  

    my_register.update_pane(my_register.selected_style_str, "style_name", my_register.right_pane)    
    my_register.update_pane("Style Index: "+str(my_register.selected_style), "style_name_index", my_register.right_pane)    
def display_theme_name(choice):
    global my_register  

    my_register.update_pane(my_register.selected_theme, "theme_name", my_register.right_pane )   
    my_register.update_pane("Theme Index: "+str(my_register.selected_theme_ind), "theme_name_index", my_register.right_pane )   
    my_register.update_pane(my_register.selected_theme, "theme_name_ent", my_register.right_pane )      

def display_list_styles(choice):
    global my_register
    
    my_register.update_pane(my_register.style_names, "list_styles", my_register.left_pane)
    
def display_list_widgets(choice):
    global my_register
    
    my_register.update_pane(my_register.widget_names, "list_widgets", my_register.left_pane)    
    
def reset_lists(choice):
    global my_register
    
    styvar = ctk.StringVar(value=my_register.selected_style_str)
    widgvar = ctk.StringVar(value=my_register.selected_widget)
    
    my_register.update_pane(styvar, "selected_style", my_register.left_pane)    
    my_register.update_pane(widgvar, "selected_widget", my_register.left_pane)    
    
def add_new_style():
    global my_register   
    max=len(my_register.style_names)  

    my_register.add_the_new_style()
    
    # values = my_register.style_names
    # new_style_str = "Style "+str(max)
    # my_register.selected_style_str =new_style_str
    # my_register.selected_style= max
    # values.append(new_style_str)
    
    # my_register.update_pane(values, "list_styles", my_register.left_pane)
    # my_register.update_pane(new_style_str, "selected_style", my_register.left_pane)
    
    # display_style_name(my_register.selected_theme)
    
    # display_widget_name(my_register.selected_theme)
    # display_widget_common_properties(my_register.selected_theme)
    
    # display_widget_specific_properties(my_register.selected_theme,True) 
    # reset_lists(my_register.selected_theme)   
    
    
def change_selected_theme(choice):
    global my_register
  
    #HACK
    #[ ] TRY TO USE PREVIEW WIDGET(1) = already displayed

    thind =my_register.theme_names.index(choice) 

    my_register.update_from_theme(thind)
    
    display_theme_name(choice)
    display_style_name(choice)
    display_widget_name(choice)
    display_widget_common_properties(choice)
    display_widget_specific_properties(choice) 
    reset_lists(choice)   
    
    
    display_list_styles(choice)
    display_list_widgets(choice)
    preview_widget(0)


    

def change_selected_style(choice):
    global my_register


    styleind = int(choice.split()[1])

    my_register.selected_style = styleind  
    my_register.selected_style_str = choice    
    thind = my_register.selected_theme_ind 
    widg = my_register.selected_widget    
    values = my_register.themes_data[1][thind][widg]["specific"]
    filtered_values = {key: value for key, value in values.items() if key == str(my_register.selected_style)}    
    my_register.specific_properties =filtered_values    
    display_style_name(choice)
    display_widget_specific_properties(my_register.selected_widget)
    preview_widget(0)

    
    
def change_selected_widget(choice):
    global my_register
    widind= my_register.widget_names.index(choice)
    my_register.selected_widget_ind = widind
    my_register.selected_widget = choice
    thind = my_register.selected_theme_ind     
    values = my_register.themes_data[1][thind][choice]["specific"]

    filtered_values = {key: value for key, value in values.items() if key == str(my_register.selected_style)}    
    my_register.specific_properties =filtered_values  
    

    
    
    values_com = my_register.themes_data[1][thind][choice]["common"]
    my_register.common_properties = values_com
 
       
    display_widget_name(choice)
    display_widget_common_properties(choice)

    display_widget_specific_properties(choice)
    
    
    preview_widget(0)
def code_widget(state):
    global my_register  
    
    
    my_widget=my_register.my_widgets[my_register.selected_widget]["object"]


    the_values=[]
    indicator = True

    if state:
        theme_values,indicator = my_register.get_new_values(my_register.selected_style,my_register.selected_widget, my_register.selected_theme_ind)
    #BUG:
    #[x] fix the key error problem    
    else:
        
        theme_values = TV.recupThemeValues(my_register.selected_theme_ind,my_register.selected_style,my_register.selected_widget)
        
        
    
    type = my_register.my_widgets[my_register.selected_widget]["type"]
    if indicator:
        my_register.configure_this(theme_values,type,my_widget)
        my_register.display_code(theme_values,type,my_widget)


def preview_widget(state):
    global my_register
    
    my_register.delete_previous_widget()
    
    my_widget=my_register.my_widgets[my_register.selected_widget]["object"]
    
    my_register.add_new_widget(my_widget)

    the_values=[]
    indicator = True

    if state:
        theme_values,indicator = my_register.get_new_values(my_register.selected_style,my_register.selected_widget, my_register.selected_theme_ind)
    #BUG:
    #[x] fix the key error problem    
    else:
        
        theme_values = TV.recupThemeValues(my_register.selected_theme_ind,my_register.selected_style,my_register.selected_widget)
        
        
    
    type = my_register.my_widgets[my_register.selected_widget]["type"]
    if indicator:
        my_register.configure_this(theme_values,type,my_widget)
    

        

    
  
# def create_error_zone(error_zone):
#     global my_register
    
#     display_zone= my_register.create_error_zone(error_zone)   
#     # display_zone.grid(sticky="nesw", columnspan=2, pady=20,padx=5)    
  
def correctValueWidget(event):
    global my_register    
    
    widgetvar = ctk.StringVar(value=my_register.selected_widget)    
    
    my_register.update_pane(widgetvar, "selected_widget", my_register.left_pane)    
        
  
def correctValueStyle(event):
    global my_register    
    stylevar = ctk.StringVar(value=my_register.selected_style_str)
    
    
    my_register.update_pane(stylevar, "selected_style", my_register.left_pane)    
      
        
def correctValueTheme(event):
    global my_register    
    themevar = ctk.StringVar(value=my_register.selected_theme)
    
    
    my_register.update_pane(themevar, "selected_theme_text", my_register.left_pane)    
    
def update_data()    :
    global my_register
    if my_register.theme_deletion:
        # mb = MessageBox()
        # answer = mb("Do You Want To Delete The Themes Files Permenantly ?")
        # if answer:
        my_register.delete_theme_file_data()
            
    
    
def delete_theme():
    global my_register
    mb = MessageBox()

    selected_theme = my_register.selected_theme_ind
    if selected_theme==0:
        mb("You can't Delete this theme!", "Seriously, You can't", ask=False)
        
    else:
        answer = mb("Do You Really Want to Delete These Theme ?")
        if answer:
            my_register.delete_theme()
            
    
    
        

    
def create_display_zone(left_pane):
    global my_register
    
    display_zone= my_register.create_display(left_pane)   
    display_zone.grid(sticky="nesw", columnspan=2, pady=5,padx=5)

def clean_backup_files():
    mb = MessageBox()
    answer = mb("Cleaning Backup Files.", "Do You Want to Delete Permanently Deleted Themes Files?",ask=True)
    if answer:
        TV.clean_the_backup_files()

def fill_left_pane(left_pane):
    global my_register
    
    left_pane.grid_propagate(False)
    # left_pane.grid_rowconfigure(0, weight=1)
    left_pane.grid_columnconfigure(0, weight=1)
    left_pane.grid_columnconfigure(1, weight=1)
    # left_pane.grid_columnconfigure(2, weight=1)
    
    label_themes = ctk.CTkLabel(left_pane, text="Themes", fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    label_themes.grid(row=0, column=0, padx=5, pady=5, sticky="w")

    theme_var = ctk.StringVar(value=my_register.selected_theme)    
    list_themes = ctk.CTkComboBox(left_pane, fg_color="#1e1e24",  width=250,text_color="#e4e1e9",border_color="#69355b", border_width=2, font=("MuseoModerno",14,"normal"), button_color="#69355b", dropdown_text_color="#e4e1e9",dropdown_fg_color="#121318",button_hover_color="#7f4a6e", values=my_register.theme_names, variable=theme_var, command=change_selected_theme)
    list_themes.grid(row=0, column=1, padx=5, pady=5, sticky="e")
    
    list_themes.bind("<FocusOut>",correctValueTheme)
    list_themes.bind("<Return>",correctValueTheme)
    
    my_register.add_to_left_pane(list_themes)
    
    
    frame_theme_buttons =  ctk.CTkFrame(left_pane, fg_color="transparent")
    frame_theme_buttons.grid(row=1, column=1, padx=5, pady=5,sticky="e"    )    
    
    button_delete_th = ctk.CTkButton(frame_theme_buttons,text="➖Delete", fg_color="#debecd",width=30,text_color="#402a36", hover_color="#D5B7C5", command = delete_theme)
    button_delete_th.grid(row=0, column=1, padx=5, pady=5, sticky="e")
    
    
    button_update_data = ctk.CTkButton(frame_theme_buttons,text="⚠️Clean Backup Files", fg_color="#debecd",width=30,text_color="#402a36", hover_color="#D5B7C5", command = clean_backup_files)
    button_update_data.grid(row=0, column=0, padx=5, pady=5, sticky="e")    

    label_styles = ctk.CTkLabel(left_pane, text="Styles", fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    label_styles.grid(row=2, column=0, padx=5, pady=5, sticky="w")
    
    sty_var = ctk.StringVar(value=my_register.selected_style_str)
    list_styles = ctk.CTkComboBox(left_pane, fg_color="#1e1e24",  width=250,text_color="#e4e1e9",border_color="#69355b", border_width=2, font=("MuseoModerno",14,"normal"), button_color="#69355b",dropdown_text_color="#e4e1e9",dropdown_fg_color="#121318",button_hover_color="#7f4a6e", values=my_register.style_names, command=change_selected_style, variable=sty_var)
    list_styles.grid(row=2, column=1, padx=5, pady=5, sticky="e")  
    
    list_styles.bind("<FocusOut>",correctValueStyle)
    list_styles.bind("<Return>",correctValueStyle)
      
    my_register.add_to_left_pane(list_styles)

    button_add = ctk.CTkButton(left_pane,text="➕Add", fg_color="#69355b",width=30,text_color="#e4e1e9",hover_color="#7f4a6e", command = add_new_style)
    button_add.grid(row=3, column=1, padx=5, pady=5, sticky="e")
    
    label_widgets = ctk.CTkLabel(left_pane, text="Widgets", fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    label_widgets.grid(row=4, column=0, padx=5, pady=5, sticky="w")

    widg_var = ctk.StringVar(value=my_register.selected_widget)

    list_widgets = ctk.CTkComboBox(left_pane, fg_color="#1e1e24",  width=250,text_color="#e4e1e9",border_color="#69355b", border_width=2, font=("MuseoModerno",14,"normal"), button_color="#69355b", dropdown_text_color="#e4e1e9",dropdown_fg_color="#121318",button_hover_color="#7f4a6e", values=my_register.widget_names,command=change_selected_widget,variable=widg_var )
    list_widgets.grid(row=4, column=1, padx=5, pady=5, sticky="e")    
    my_register.add_to_left_pane(list_widgets)
    
    list_widgets.bind("<FocusOut>",correctValueWidget)
    list_widgets.bind("<Return>",correctValueWidget)
    
    create_display_zone(left_pane)
    preview_widget(0)

def fill_right_pane(right_pane):    
    global my_register

    right_pane.pack_propagate(False)
    top_rframe = ctk.CTkFrame(right_pane, height=160, fg_color="transparent",border_color="#968e98", border_width=1, corner_radius=0)
    top_rframe.pack(pady=2,padx=2, fill="x", side="top")
    top_rframe.pack_propagate(False)
    
    top_rframe_title=ctk.CTkFrame(top_rframe, height=50, fg_color="transparent", corner_radius=0)
    top_rframe_title.pack(pady=2,padx=2, fill="x")
    top_rframe_title.pack_propagate(False)
    

    theme_name_label = ctk.CTkLabel(top_rframe_title, text=my_register.selected_theme, fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    theme_name_label.pack(pady=10,padx=10, side="left")    
    my_register.add_to_right_pane(theme_name_label)    
    
    style_name = ctk.CTkLabel(top_rframe_title, text=my_register.selected_style_str, fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    style_name.pack(pady=10,padx=10, side="right")
    my_register.add_to_right_pane(style_name)
    
    
    top_rframe_title_i=ctk.CTkFrame(top_rframe, height=40, fg_color="transparent", corner_radius=0)
    top_rframe_title_i.pack(pady=2,padx=2, fill="x")
    top_rframe_title_i.pack_propagate(False)
    

    theme_name_label_i = ctk.CTkLabel(top_rframe_title_i, text="Theme Index: "+ str(my_register.selected_theme_ind), fg_color="transparent", text_color="#F4BA9D",font=("MuseoModerno",18,"normal"))
    theme_name_label_i.pack(pady=10,padx=10, side="left")    
    my_register.add_to_right_pane(theme_name_label_i)    
    
    style_name_i = ctk.CTkLabel(top_rframe_title_i, text="Style Index: "+str(my_register.selected_style), fg_color="transparent", text_color="#F4BA9D",font=("MuseoModerno",18,"normal"))
    style_name_i.pack(pady=10,padx=10, side="right")
    my_register.add_to_right_pane(style_name_i)
        
  
    
    top_rframe_theme=ctk.CTkFrame(top_rframe, height=50, fg_color="transparent", corner_radius=0)
    top_rframe_theme.pack(pady=2,padx=2, fill="x")
    top_rframe_theme.grid_propagate(False)    
    
    
    
    
    middle_rframe_1_label = ctk.CTkLabel(top_rframe_theme, text="Theme's Name", fg_color="transparent", text_color="#e4e1e9",font=("MuseoModerno",16,"bold"))
    middle_rframe_1_label.grid(pady=10,padx=10, row=1, column=0, sticky="w")

    middle_rframe_1_entry = ctk.CTkEntry(top_rframe_theme, width=300,         fg_color= "#121318",text_color= "#e4e1e9",border_color= "#69355b",border_width=2,
placeholder_text_color= "#130e11", font=("MuseoModerno",14,"normal"))
    middle_rframe_1_entry.grid(pady=10,padx=10, row=    1, column=1, sticky="w")   
    my_register.theme_name_widget = middle_rframe_1_entry 
    middle_rframe_1_entry.insert(0,my_register.selected_theme)
    

    
    bottom_rframe = ctk.CTkFrame(right_pane, height=50, fg_color="transparent",)
    bottom_rframe.pack(pady=2,padx=2,fill="x", side="bottom")


    bottom_rfframe_savebtn = ctk.CTkButton(bottom_rframe, text="Save", hover_color="#e9a6d3", fg_color="#f6b2df", text_color="#4f1e43", font=("MuseoModerno",14,"bold"), width=150, height=35, command=my_register.save_this_theme)   

    bottom_rfframe_savebtn.pack(pady=10,padx=10, side ="right")
    
    bottom_rframe_saveasbtn = ctk.CTkButton(bottom_rframe, text="Copy As New Theme", fg_color="#f6b2df", text_color="#4f1e43", font=("MuseoModerno",14,"bold"), width=150, height=35,hover_color="#e9a6d3", command=my_register.save_new_theme)   
    bottom_rframe_saveasbtn.pack(pady=10,padx=10, side ="right")  
    
    
    bottom_rframe_previewbtn = ctk.CTkButton(bottom_rframe, text="preview", fg_color="#4f1e43", text_color="#e4e1e9", font=("MuseoModerno",14,"bold"), width=150, height=35,hover_color="#7f4a6e",border_width =5,border_color="#f6b2df", command=lambda: preview_widget(1))   
    bottom_rframe_previewbtn.pack(pady=10,padx=10, side ="left")  

    bottom_rfframe_code = ctk.CTkButton(bottom_rframe, text="Export To Code", fg_color="#4f1e43", text_color="#e4e1e9", font=("MuseoModerno",14,"bold"), width=150, height=35,hover_color="#7f4a6e",border_width =2,border_color="#f6b2df", command=lambda: code_widget(1))   
    bottom_rfframe_code.pack(pady=10,padx=10, side ="left")
    
    my_register.create_error_zone(bottom_rframe)
    
      
    
    middle_rframe = ctk.CTkFrame(right_pane, height=400, fg_color="transparent",)
    middle_rframe.pack(pady=2,padx=2, fill="x", )
    
    middle_rframe_1 = ctk.CTkFrame(middle_rframe,height=50, fg_color="transparent")
    middle_rframe_1.pack(pady=0, fill="x", )
    middle_rframe_1.grid_propagate(False)
    

    
    
    widget_name = ctk.CTkLabel( middle_rframe_1, text=my_register.selected_widget, fg_color="transparent", text_color="#f6b2df",font=("MuseoModerno",18,"normal"))
    widget_name.grid(pady=10,padx=10, row=0, column=0,sticky ="w")   
    
    my_register.add_to_right_pane(widget_name)
    my_register.add_to_right_pane(middle_rframe_1_entry)
    
                  
#     middle_rframe_1_label = ctk.CTkLabel(middle_rframe_1, text="Theme's Name", fg_color="transparent", text_color="#e4e1e9",font=("MuseoModerno",16,"bold"))
#     middle_rframe_1_label.grid(pady=10,padx=10, row=0, column=0, sticky="w")
    
#     middle_rframe_1_entry = ctk.CTkEntry(middle_rframe_1, width=300,         fg_color= "#121318",text_color= "#e4e1e9",border_color= "#69355b",border_width=2,
# placeholder_text_color= "#f6b2df", font=("MuseoModerno",14,"normal"))
#     middle_rframe_1_entry.grid(pady=10,padx=10, row=    0, column=1, sticky="w")
    
    
    middle_rframe_2 = ctk.CTkFrame(middle_rframe, height=125, fg_color="transparent")
    middle_rframe_2.pack(pady=0, fill="x", )         
    middle_rframe_2.grid_propagate(False)
    middle_rframe_2.grid_rowconfigure(0, weight=1)
    middle_rframe_2.grid_columnconfigure(1, weight=1)    
    
    middle_rframe_2_label = ctk.CTkLabel(middle_rframe_2, text="Common Properties", fg_color="transparent", text_color="#e4e1e9",font=("MuseoModerno",16,"bold"))
    middle_rframe_2_label.grid(pady=10,padx=10, row=0, column=0, sticky="w")
    
    middle_rframe_2_text = ctk.CTkTextbox(middle_rframe_2, width=600, height=125,  border_width=2,       fg_color= "#121318",text_color= "#e4e1e9",border_color= "#69355b", font=("MuseoModerno",14,"normal"))
    middle_rframe_2_text.grid(pady=10,padx=10, row=0, column=1, sticky="e")
    my_register.add_to_right_pane(middle_rframe_2_text)
    the_values = json.dumps( my_register.common_properties,indent=2)
    middle_rframe_2_text.insert("0.0", the_values)  

    my_register.common_properties_widget= middle_rframe_2_text

       
    middle_rframe_3 = ctk.CTkFrame(middle_rframe, height=275, fg_color="transparent")
    middle_rframe_3.pack(pady=0, fill="x", )
    middle_rframe_3.grid_propagate(False)
    middle_rframe_3.grid_rowconfigure(0, weight=1)
    middle_rframe_3.grid_columnconfigure(1, weight=1)
    
    middle_rframe_3_label = ctk.CTkLabel(middle_rframe_3, text="Specific Properties", fg_color="transparent", text_color="#e4e1e9",font=("MuseoModerno",16,"bold"))
    middle_rframe_3_label.grid(pady=10,padx=10, row=0, column=0, sticky="w")    
    middle_rframe_3_text = ctk.CTkTextbox(middle_rframe_3, width=600, height=275,  border_width=2,       fg_color= "#121318",text_color= "#e4e1e9",border_color= "#69355b", font=("MuseoModerno",14,"normal"))
    middle_rframe_3_text.grid(pady=10,padx=10, row= 0, column=1, sticky="e")    
    my_register.add_to_right_pane(middle_rframe_3_text)
    the_values = json.dumps( my_register.specific_properties,indent=2)
    middle_rframe_3_text.insert("0.0", the_values)   
    
    my_register.specific_properties_widget= middle_rframe_3_text
    
def get_select_themes_styles():
     global my_register  
     my_register = the_register_class()

def add_panes(mw):  
    get_select_themes_styles()
    
    container = ctk.CTkFrame(mw, width=1200, height=550, fg_color="transparent")
    container.pack(pady=0,padx=0, side="top")
    
    right_pane = ctk.CTkFrame(container, width=800, height=550,fg_color="transparent",border_color="#968e98", border_width=2)
    right_pane.pack(side="right",  ) 
    fill_right_pane(right_pane)
    
    left_pane = ctk.CTkFrame(container, width=400, height=550, fg_color="transparent",border_color="#968e98", border_width=0)
    left_pane.pack()
    fill_left_pane(left_pane)
    
    
    bottom_pane = ctk.CTkFrame(mw, width=1200, height=50, fg_color="transparent",border_color="#968e98", border_width=0)
    
      
    bottom_pane.pack(side="bottom", )
    fill_left_bottom_pane(bottom_pane)

def setIcon(window):
    base_dir = os.path.dirname(os.path.abspath(__file__))
        
    if sys.platform.startswith("win"):
        file_path=os.path.join(base_dir+"\\ASSETS\\", "prj-icon.png")
        window.iconbitmap(file_path)
    else:
        file_path=os.path.join(base_dir, "\\ASSETS\\prj-icon.png")
        window.icon_image = tk.PhotoImage(file=file_path)
        window.iconphoto(True, window.icon_image)
        
    window.iconpath = ImageTk.PhotoImage(file=file_path)
    window.wm_iconbitmap()
    window.iconphoto(False, window.iconpath)

def show_config_window():
    main_window = ctk.CTk()
    main_window.title("Themes Configuration")
    main_window.geometry("1200x600+45+25")     
    main_window.configure(fg_color="#121318")
    main_window.resizable(False,False)
    setIcon(main_window)
    add_panes(main_window)


    main_window.mainloop()

def config_themes():
    show_config_window()


