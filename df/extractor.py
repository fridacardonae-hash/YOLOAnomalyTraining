#Script para segregar las imagenes con el nombre en components.json a una carpeta especifica
import shutil

import datetime as datetime
import json
import os
import time
import cv2
import uuid

from PIL import Image

OK_folder = r"D:\proyect\MeshDetection\training\df\samples"
samples_folderok = r"\\10.232.4.39\pmxbushare\PMX-BU8-ENG\17. Set-up Team\Frida\LighthouseAOI\OK"

'''
i=0
with open ("COMPONENTS.json", "r") as f:
    folder_comp = json.load(f)

#Crear folders por componente
for key, value in folder_comp.items():
    img_name = key
    folder_name = value
    #print(f"folder {folder_name}, img {img_name}")
    folder_pathok = os.path.join(OK_folder,folder_name)
    folder_pathng = os.path.join(NG_folder, folder_name)
    os.makedirs(folder_pathok, exist_ok=True)
    os.makedirs(folder_pathng, exist_ok=True)
    print("Folders listos")'''

#separar imagenes por folder

folder_name = "foam"
folder_pathok = os.path.join(OK_folder,folder_name)
os.makedirs(folder_pathok, exist_ok=True)
timestamp = time.strftime("%H%M%S%Y")
print(timestamp)
print("Folders listos")

'''for root, dirs, files in os.walk(samples_folderok):
    print(dirs)
    #print(files)
    for d in dirs:
        if d == "OriginalImage":
            folders = os.listdir(os.path.join(root,d))
            print(folders)'''
unique_id = uuid.uuid4().hex  

for dia in os.listdir(samples_folderok):
    path0 = os.path.join(samples_folderok, dia)            
    for folder in os.listdir(path0):
        print(folder)
        if folder == "OriginalImage":
            path1 = os.path.join(path0,folder)
            for carpeta in os.listdir(path1):   
                if carpeta == "Foam_Inspection1":
                    path2 = os.path.join(path1, carpeta)
                    for file in os.listdir(path2):
                        if file.endswith(".bmp"):
                            print ("Imagen encontrada", file)
                            
                            isn = file.split("_")
                            isnFinal = isn[0]
                            print("isnF", isnFinal)
                            
                            image = Image.open(os.path.join(path2,file))
                            roi1 = (1637, 682, 2065, 1098)
                            image_snip1 = image.crop(roi1)
                            image_snip1.save(f"{OK_folder}/{file}_{unique_id}_1.jpeg")
                            
                            roi2 = (3378, 736, 3853, 1130)
                            image_snip2 = image.crop(roi2)
                            image_snip2.save(f"{OK_folder}/{file}_{unique_id}_2.jpeg")
                            
                            roi3 = (1518, 2480, 2097, 2900)
                            image_snip3 = image.crop(roi3)
                            image_snip3.save(f"{OK_folder}/{file}_{unique_id}_3.jpeg")
                            
                            roi4 = (3324, 2502, 3825, 2951)
                            image_snip4 = image.crop(roi4)
                            image_snip4.save(f"{OK_folder}/{file}_{unique_id}_4.jpeg")
                            time.sleep(1)
                            counter=+ 1
                    
            
            
            
            
            
            
            




        
