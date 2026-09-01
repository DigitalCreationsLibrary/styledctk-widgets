
global the_register
the_register={
    "num_themes":4,
    "themes":{
        0:
            {"theme_id": 0, "theme_name": "theme 0","theme_file":"theme0.json",'num_styles':7},
        1:
            {"theme_id": 1, "theme_name": "theme 1","theme_file":"theme1.json",'num_styles':7 },
        2:
            {"theme_id": 2, "theme_name": "theme 2","theme_file":"theme2.json",'num_styles':7  },
        3:
            {"theme_id": 3, "theme_name": "theme 3","theme_file":"theme3.json",'num_styles':7},
    }
    
}

all_widgets={
"button":{"name":"CTkButton","type":1},
"label":{"name":"CTkLabel","type":1},
"entry"    :{"name":"CTkEntry","type":1},
"radiobutton":{"name":"CTkRadioButton","type":1},
"frame":{"name":"CTkFrame","type":1},
"textbox":{"name":"CTkTextbox","type":1},
"scrollbar":{"name":"CTkScrollbar","type":1},
"slider": {"name":"CTkSlider","type":1},
"combobox":{"name":"CTkComboBox","type":1},
"checkbox":{"name":"CTkCheckBox","type":1},
"scrollableframe":{"name":"CTkScrollableFrame","type":1},
"optionmenu":{"name":"CTkOptionMenu","type":1},
"segmentedbutton":{"name":"CTkSegmentedButton","type":1},
"switch":{"name":"CTkSwitch","type":1},
"progressbar": {"name":"CTkProgressBar","type":1},
"inputdialog": {"name":"CTkButton","type":2},
"tabview":{"name":"CTkTabview","type":3},
}

from pathlib import Path
import json
import sys

# from ...COMM.messagebox import MessageBox
from styledctk_widgets.COMM  import MessageBox

    # file_name="theme"+str(theme) +".json" 
def delete_theme_from_register(deleted_theme_ids, deleted_data):
    print("I am deleting the themes from the register file")
    # the_register["num_themes"] = the_register["num_themes"] - len(deleted_themes)
    save_new_register()
 
def save_new_register() :
    global the_registers
    global all_widgets
    
    file_name = "the_register.json"    
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent
    full_path = grandparent_directory / file_name  
    try:
        with open(full_path, 'w') as f:
            data = {}     
            data.update({"the_register":the_register})
            data.update({"all_widgets":all_widgets})
            
            try:
                json.dump(data,f)
            except:
                mb = MessageBox()
                mb("A problem happend with the saving.\nThe new configuration couldn'tbe saved !","The Values must be manually corrected!" ,ask=False)
                sys.exit()
    except FileNotFoundError:
        mb = MessageBox()
        mb("Missing the_registe.json file.\nThe Library Must be reinstalled !","The missing file: \n"+str(full_path), ask=False)
        sys.exit()
    
    
def get_register_from_file()    :
    global the_register
    global all_widgets

    file_name = "the_register.json"    
    current_script_path = Path(__file__).resolve()
    grandparent_directory = current_script_path.parent.parent
    full_path = grandparent_directory / file_name  
    try:
        with open(full_path, 'r') as f:
            try:
                data = json.load(f)                    
                register = data["the_register"]
                widgets = data["all_widgets"]
                the_themes = register["themes"]
                new_themes = {int(k): v for k, v in the_themes.items()}
                register.update({"themes":new_themes})
                if register:
                    the_register = register 
                    all_widgets= widgets
                return [the_register, all_widgets]

            except:
                mb = MessageBox()
                mb("the_registe.json file is corrupted.\nThe Library Must be reinstalled !","The corrupted file: \n"+str(full_path), ask=False)
                sys.exit()

                
        
    except FileNotFoundError:
        mb = MessageBox()
        mb("Missing the_registe.json file.\nThe Library Must be reinstalled !","The missing file: \n"+str(full_path), ask=False)
        sys.exit()
        
