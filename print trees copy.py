import os

import os

def list_files(startpath):
    txt = ""
    # 想要忽略的文件夹集合（提高查找效率）
    ignore_dirs = {'.git', '.vscode','site-packages'}
    
    for root, dirs, files in os.walk(startpath):
        
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        
        level = root.replace(startpath, '').count(os.sep)
        indent = ' ' * 4 * level
        txt += '{}{}/'.format(indent, os.path.basename(root)) + '\n'
        
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            txt += '{}{}'.format(subindent, f) + '\n'
            
    return txt

directory_structure = list_files(os.getcwd())

with open('directory_structure.txt', 'w', encoding='utf-8') as file:
    file.write(directory_structure)

skip_folders = ['.git', '__pycache__', 'venv', '.vscode']



directory_structure = list_files(os.getcwd())

with open('directory_structure.txt', 'w', encoding='utf-8') as file:
    file.write(directory_structure)
