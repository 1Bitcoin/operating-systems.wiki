import os
import re

directory = "./lecture"
namefiles = sorted(filter(lambda x: x.endswith('.md'), os.listdir(directory)))

_sidebar = "Лекции:\n"

for namefile in namefiles:
    namefile = f"{directory}/{namefile}"
    with open(namefile, encoding="utf-8") as file:
        header = file.readline()
        header = re.sub(r'(#\s|\n)', '', header)
        url = re.sub(r'.\w*$', '', namefile)
        _sidebar += f"    1. [{header}]({url})\n"

with open("_Sidebar.md", "wt", encoding="utf-8") as file:
    file.write(_sidebar)