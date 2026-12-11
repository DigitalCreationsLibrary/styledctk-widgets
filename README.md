# styledctk-widgets

[![PyPI - Version](https://img.shields.io/pypi/v/styledctk-widgets.svg)](https://pypi.org/project/styledctk-widgets)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/styledctk-widgets.svg)](https://pypi.org/project/styledctk-widgets)

-----

## Table of Contents

- [styledctk-widgets](#styledctk-widgets)
  - [Table of Contents](#table-of-contents)
  - [Installation](#installation)
  - [License](#license)
- [Example](#example)

## Installation

```console
pip install styledctk-widgets
```

## License

`styledctk-widgets` is distributed under the terms of the following  [License](https://github.com/DigitalCreationsLibrary/styledctk-widgets?tab=License-1-ov-file).

# Example
In the example, a SCTkButton widget is used. The theme number is 0, and the style number is 0

```python
from styledctk_widgets import SCTkButton 

import customtkinter as ctk


def oneB():
    main_window = ctk.CTk()
    main_window.geometry("300x200")
    main_window.title("Testing the library")
    # if used theme and style set to -1 or not defined, the default theme and style will be used
    # The default theme and style are defined are set only when you use the SCTk class
    but= SCTkButton(main_window, theme=0,style=0)
    but.pack(padx=20,pady=20)
    
    main_window.mainloop()
    
    
if __name__=="__main__":
    oneB()
```

To create new **themes** or new **styles**, you can use the library using the folowing command:

```shell
styledctk-widgets config
```
This is the Interface you will get:
![alt text](image.png)
