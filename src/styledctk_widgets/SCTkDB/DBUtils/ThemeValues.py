import json
import copy
import os
import glob

import logging
from pathlib import Path
from styledctk_widgets.SCTkDB.DBUtils.register import  get_register_from_file,save_new_register, delete_theme_from_register

import sys

# from ...COMM.messagebox import MessageBox
from styledctk_widgets.COMM  import MessageBox



the_register,all_widgets = get_register_from_file()
num_themes = the_register["num_themes"]
themes = the_register["themes"]
themes_id_ind={"ids":{},"inds":{}}
empty_dict = {}
data = [empty_dict for _ in range(num_themes)]
not_define =False
defined=[not_define for _ in range(num_themes)]

app_theme =0
app_style =0

def get_me_my_new_theme_values():
    global num_themes
    global the_register
    global themes_id_ind
    return [num_themes, the_register["num_themes"], themes_id_ind]

def set_me_my_new_theme_value():
    global num_themes
    global the_register
    num_themes = the_register["num_themes"]

def set_new_mapping(new_mapping): 
    global themes_id_ind

    themes_id_ind = new_mapping



def update_register(selected_theme_ind,new_theme_name,new_theme_id, new_ind):
    global the_register  
    global num_themes      

    the_register.update({"num_themes":num_themes+1})
    the_selected_id = themes_id_ind["inds"][selected_theme_ind]
    new_theme_data = copy.deepcopy( the_register["themes"][the_selected_id])
    new_theme_file = "theme"+str(new_theme_id)+".json"
    new_theme_data.update({"theme_name":new_theme_name, "theme_file":new_theme_file,"theme_id":new_theme_id})
    
    the_register["themes"].update({new_theme_id:new_theme_data})
    num_themes = num_themes+1
    
    update_num_styles(selected_theme_ind)
    save_new_register()


def getValuesFromFile(ind,id,style):
    global data
    global defined
 
    # file_name="theme"+str(theme) +".json" 
    # id = themes[theme]["theme_id"]
    file_name = "theme"+str(id)+".json"
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent
    full_path = grandparent_directory / file_name  
    try:
        with open(full_path, 'r') as f:
            try:
                data[ind] = json.load(f)
                defined[ind] = True
            except:
                mb = MessageBox()
                mb("json theme file is corrupted.\nThe Library Must be reinstalled !","The corrupted file: \n"+str(full_path), ask=False)
                sys.exit()
                
    except FileNotFoundError:
            mb = MessageBox()
            mb("Missing theme"+str(id)+".json file.\nThe Library Must be reinstalled !","The missing file: \n"+str(full_path), ask=False)
            sys.exit()
        

def getJSValues(theme_ind: int,theme_id, style:int , widget:str) -> dict:
    global data
    global defined    
    global the_register
  
    #BUG
    #fIX styles add widget change bug
    # num_styles = the_register["themes"][theme]["num_styles"]
    # if style >= num_styles:
    #     style=0
    if not defined[theme_ind]:
        getValuesFromFile(theme_ind, theme_id, style)
 
    widg_data = data[theme_ind][widget]    
    common = widg_data["common"]
    specific = widg_data["specific"]
    values = specific[str(style)]
    values = common | values  
        

    return values

def getValues(common , specific,style, theme_ind,widget) -> dict:
    global data
    global defined      
    global themes_id_ind  
    
    
    indicator = True
    try:
        widg_common = json.loads(common,)
        widg_specific = json.loads(specific,)
        common = widg_common
        values= {}
        if str(style) in widg_specific.keys():
            values = widg_specific[str(style)]
        else:
            indicator = False
        values = common | values  
        
    except json.JSONDecodeError as e:
            indicator = False
            theme_id = themes_id_ind["inds"][theme_ind]
            values =  getJSValues(theme_ind,theme_id, style , widget) 
  
    return [values,indicator]

def save_data_to_file(selected_theme_ind):
    global data
    global the_register

     
    theme_id = the_register["themes"][selected_theme_ind]["theme_id"]
    file_name= "theme"+str(theme_id)+".json"
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent
    full_path = grandparent_directory / file_name 
    try:
        with open(full_path, 'w') as f:

            try:
                json.dump(data[selected_theme_ind], f)
                
            except:
                mb = MessageBox()
                mb("Configuration not saved to the file.\nThe file Must be edited manually !","The file: \n"+str(full_path), ask=False)
                sys.exit()
                
                
    except FileNotFoundError:
            mb = MessageBox()
            mb("Missing theme"+str(id)+".json file.\nThe Library Must be reinstalled !","The missing file: \n"+str(full_path), ask=False)
            sys.exit()
            
        

def save_new_theme_name(selected_theme_ind,new_theme_name):
    global the_register        
    
    the_register["themes"][selected_theme_ind].update({"theme_name":new_theme_name})
    save_new_register()
    
    
    
def update_num_styles(selected_theme_ind)  :
    global data
    global the_register
  
    
    key = list(data[selected_theme_ind].keys())[0]
    styles = data[selected_theme_ind][key]["specific"].keys()
    new_num_styles = len(styles)
    
    the_theme_id = themes_id_ind["inds"][selected_theme_ind]
    the_register["themes"][the_theme_id].update({"num_styles":new_num_styles})
    
    #TODO:
    #[ ] not just update the new num styles, but the list of styles too?
    
    

def save_num_styles(selected_theme_ind):
    update_num_styles(selected_theme_ind)
    save_new_register()
    
    
def save_to_theme(new_theme_name, new_common, new_specific, selected_theme_ind, selected_style, selected_widget):
    global data
    global defined


    data[selected_theme_ind][selected_widget].update({"common":new_common})
    data[selected_theme_ind][selected_widget]["specific"].update({str(selected_style):new_specific})
    save_data_to_file(selected_theme_ind)
    if new_theme_name:
        save_new_theme_name(selected_theme_ind,new_theme_name)
    save_num_styles(selected_theme_ind)    
    
    # if selected_style > the_register["themes"][selected_theme_ind]["num_styles"]:
    #     the_register["themes"][selected_theme_ind].update({"num_styles":selected_theme_ind})

    

def format_values(values,widget):
   
    if widget not in set(["frame","scrollbar","slider","scrollableframe","progressbar","tabview"]):
        if "font" in values.keys():
            values.update({'font':tuple(values["font"])})
        
    if widget in set(["scrollableframe"]):
        if "label_font" in values.keys():
            values.update({'label_font':tuple(values["label_font"])})
        
    if widget  in set(["combobox","optionmenu"]):
        if "dropdown_font" in values.keys():        
            values.update({'dropdown_font':tuple(values["dropdown_font"])})
        
    if widget in set(["button","scrollbar","combobox","slider","radiobutton",]):
        if "hover" in values.keys():
            values.update({'hover':True if values["hover"]==1 else False })   
        
    if widget in set(["textbox"]):
        if "activate_scrollbars" in values.keys():
            values.update({'activate_scrollbars':True if values["activate_scrollbars"]==1 else False })     
            
    if widget in set(["optionmenu","segmentedbutton"]):
        if "dynamic_resizing" in values.keys():
            values.update({'dynamic_resizing':True if values["dynamic_resizing"]==1 else False })                 
              
    return values

def recupThemeValues(theme_ind: int, style:int, widget : str) -> dict:
    global the_register
    global data
    global themes_id_ind
    values : dict
    # recupAllThemes()
    reset_indexes()
    theme_id = themes_id_ind["inds"][theme_ind]
    
    
    # logging.debug(str(len(data[theme_ind][widget]["specific"].keys())))
    

    values = getJSValues(theme_ind,theme_id,style, widget)
    values = format_values(values, widget)
    return values



def recup_these_values(common, specific, style,widget, theme) -> dict:
        
    
        values : dict
        values,indicator = getValues(common,specific,style, theme,widget)
        if values:
            values = format_values(values, widget)
        else:
            return None
        return [values,indicator]

    

    
def setTheme(theme:int, style:int) -> None:    
    global app_theme
    global app_style
    app_theme = theme
    app_style = style

def reset_indexes()  :
    global data
    global the_register
    global all_widgets
    global num_themes
    global themes_id_ind
    ind=0


    
    for i in the_register["themes"].keys():
    # for i in range (num_themes):
        id = the_register["themes"][i]["theme_id"]
        
 
        themes_id_ind["ids"].update({id:ind})
        themes_id_ind["inds"].update({ind:id})         
        ind=ind+1
        
    
    num_ids=len(themes_id_ind["ids"].keys())
    num_inds=len(themes_id_ind["inds"].keys())




    
def recupAllThemes() -> list:
    global data
    global the_register
    global all_widgets
    global num_themes
    global themes_id_ind
    ind=0
    #BUG
    #[ ] fix the styles length number

    for i in the_register["themes"].keys():
    # for i in range (num_themes):
        id = the_register["themes"][i]["theme_id"]
        
        for j in the_register["themes"][i]["styles"].keys():
        # for j in range(themes[i]["num_styles"]):                     
             getValuesFromFile(ind,id, j)
        themes_id_ind["ids"].update({id:ind})
        themes_id_ind["inds"].update({ind:id})         
        ind=ind+1
        
    
    num_ids=len(themes_id_ind["ids"].keys())
    num_inds=len(themes_id_ind["inds"].keys())



    return [the_register,data, all_widgets,themes_id_ind]
def save_data_to_new_file(new_theme_id, new_ind):

        global data
        global the_register
        global num_themes

        file_name= "theme"+str(new_theme_id)+".json"
        current_script_path = Path(__file__).resolve()
        grandparent_directory = current_script_path.parent.parent
        full_path = grandparent_directory / file_name 

        try:
            with open(full_path, 'w') as f:
            # data[theme] = json.load(f)
            # defined[theme] = True
            # data[selected_theme_ind][].update({})

                try:
                    json.dump(data[new_ind], f)
                except:
                    mb = MessageBox()
                    mb("Configuration not saved to the file.\nThe file Must be edited manually !","The file: \n"+str(full_path), ask=False)
                    sys.exit()
                
        except FileNotFoundError:
            mb = MessageBox()
            mb("Missing theme"+str(new_theme_id)+".json file.\nThe Library Must be reinstalled !","The missing file: \n"+str(full_path), ask=False)
            sys.exit()

def save_to_new_theme(new_theme_name, new_common, new_specific, selected_theme_ind, selected_style, selected_widget):
    global data
    global the_register
    global themes_id_ind

  
    
    new_theme_id=the_register["the_counter"]
    the_register["the_counter"]=the_register["the_counter"]+1
    new_ind = the_register["num_themes"]


  
    themes_id_ind["ids"].update({new_theme_id:new_ind})
    themes_id_ind["inds"].update({new_ind:new_theme_id})


    
    
    new_theme_data = copy.deepcopy(data[selected_theme_ind])    
    new_theme_data[selected_widget].update({"common":new_common})
    new_theme_data[selected_widget]["specific"].update({str(selected_style):new_specific})
    data.append(new_theme_data)
    
    defined.append(True)

    save_data_to_new_file(new_theme_id, new_ind)
    update_register(selected_theme_ind,new_theme_name,new_theme_id, new_ind)



def clean_the_backup_files():
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent 
    pattern = os.path.join(grandparent_directory, "*-bk.json")
    mb=MessageBox()
    for file_path in glob.glob(pattern):
        if os.path.isfile(file_path):
            try:
                os.remove(file_path)
                # print(f"Deleted: {file_path}")
            except:
                mb("Unknown Error. Sorry!")
                sys.exit()
    
    mb("Cleaning Done!",ask=False)
def delete_theme_files(deleted_themes_ids, deleted_data)    :
    global themes_id_ind

    register = deleted_data[0]

    # themes = deleted_data[1]
    
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent    
    for id in deleted_themes_ids:        
        file_name = "theme"+str(id)+".json"
        new_file_name = "theme"+str(id)+"-bk.json"
        full_path = grandparent_directory / file_name  
        new_full_path = grandparent_directory / new_file_name  
        try:
            os.rename(full_path, new_full_path)
            #os.remove(full_path)

                
        except FileNotFoundError:
            mb = MessageBox()
            mb("Missing theme"+str(id)+".json file.\nThe File Must be reinstalled","The missing file: \n"+str(full_path), ask=False)
            sys.exit()

        except FileExistsError:
            mb = MessageBox()
            mb(new_file_name+ " exists \n You should clean backup files", ask=False)
            sys.exit()

            

    
    
def delete_these_themes(deleted_themes_ids, deleted_data):
    global data
    global defined
    global the_register
 
    for i in range (len(deleted_themes_ids)):        
        del defined[i]
    # logging.debug(data[18]["button"]["common"])
    delete_theme_files(deleted_themes_ids, deleted_data)
    delete_theme_from_register(deleted_themes_ids, deleted_data)
    