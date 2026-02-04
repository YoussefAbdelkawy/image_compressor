import PIL
from PIL import Image
from tkinter.filedialog import *

file_path=askopenfilename()
img=PIL.Image.open(file_path)

if img.mode in ('RGBA', 'LA', 'P'):
    img = img.convert('RGB')

myHeight, myWidth=img.size

img=img.resize((myHeight,myWidth), PIL.Image.LANCZOS )
save_path=asksaveasfilename()

img.save(save_path+"_compressed.JPG")

