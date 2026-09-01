# SPDX-FileCopyrightText: 2025-present DigitalCreationsLibrary <aimosta.official@gmail.com>
#
# SPDX-License-Identifier: MIT
import click


from styledctk_widgets.__about__ import __version__
# from styledctk_widgets.SCTkWidgets import SCTkButton, SCTk, SCTkEntry, SCTkRadioButton, SCTkFrame, SCTkTextbox, SCTkLabel, SCTkScrollbar,SCTkComboBox, SCTkCheckBox, SCTkScrollableFrame, SCTkOptionMenu, SCTkSegmentedButton, SCTkSwitch, SCTkProgressBar, SCTkInputDialog, testssf2

from styledctk_widgets.SCTkWidgets import  testbutton, testtk, testentry, testradiobutton, testframe, testtextbox, testlabel, testscrollbar, testcombobox, testcheckbox, testscrollableframe, testoptionmenu, testsegmentedbutton, testswitch, testprogressbar, testinputdialog, testslider, testtabview


from styledctk_widgets.SCTkDB.test import teststuff


from styledctk_widgets.UI import config_themes


@click.group(context_settings={"help_option_names": ["-h", "--help"]}, invoke_without_command=True)
@click.version_option(version=__version__, prog_name="styledctk-widgets") 
def styledctk_widgets():
    pass



    
@styledctk_widgets.command("showsld")
@click.argument("theme")         
@click.argument("style")       
def showsld(theme, style):
    testslider(theme, style)  


@styledctk_widgets.command("showscb")
@click.argument("theme")         
@click.argument("style")   
def showscb(theme, style):
    testcombobox(theme, style)  

@styledctk_widgets.command("showsb")
@click.argument("theme")         
@click.argument("style")       
def showsb(theme, style):
    testbutton(theme, style)
        
@styledctk_widgets.command("showse")
@click.argument("theme")         
@click.argument("style")     
def showse(theme, style):
    testentry(theme, style)

@styledctk_widgets.command("showssf")
@click.argument("theme")         
@click.argument("style")   
def showssf(theme, style):
    testscrollableframe(theme, style)   
    
    
@styledctk_widgets.command("showsrb")
@click.argument("theme")         
@click.argument("style")   
def showsrb(theme, style):
    testradiobutton(theme, style)
    
@styledctk_widgets.command("shows")
@click.argument("theme")         
@click.argument("style")   
def shows(theme, style):
    testscrollbar(theme, style)    
   
@styledctk_widgets.command("showsf")
@click.argument("theme")         
@click.argument("style")   
def showsf(theme, style):
    testframe(theme, style)          
    
@styledctk_widgets.command("showst")
@click.argument("theme")         
@click.argument("style")   
def showst(theme, style):
    testtextbox(theme, style)     
    
@styledctk_widgets.command("showsl")
@click.argument("theme")         
@click.argument("style")   
def showsl(theme, style):
    testlabel(theme, style )   
    
@styledctk_widgets.command("showsck")
@click.argument("theme")         
@click.argument("style")   
def showsck(theme, style):
    testcheckbox(theme, style)     
    

    
@styledctk_widgets.command("jtest")
@click.argument("theme")         
@click.argument("style")   
def jtest(theme, style):
    # test the comment
    teststuff() 
 
    
@styledctk_widgets.command("showth")
@click.argument("theme")         
@click.argument("style")   
def showth(theme, style):
    testtk(theme, style)
    
@styledctk_widgets.command("showsom")
@click.argument("theme")         
@click.argument("style")   
def showsom(theme, style):
    testoptionmenu(theme, style)
    
@styledctk_widgets.command("showssb")
@click.argument("theme")         
@click.argument("style")   
def showssb(theme, style):
    testsegmentedbutton(theme, style)
    
    
@styledctk_widgets.command("showssw")
@click.argument("theme")         
@click.argument("style")   
def showssw(theme, style):
    testswitch(theme, style)    
        
@styledctk_widgets.command("showspb")
@click.argument("theme")         
@click.argument("style")   
def showspb(theme, style):
    testprogressbar(theme, style)           
                    
@styledctk_widgets.command("showsid")
@click.argument("theme")         
@click.argument("style")   
def showsid(theme, style):
    testinputdialog(theme, style)
        

@styledctk_widgets.command("showstv")
@click.argument("theme")         
@click.argument("style")   
def showstv(theme, style):
    testtabview(theme, style)
        
        

@styledctk_widgets.command("config")
def config():
    config_themes()
                

                