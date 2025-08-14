from PIL import Image
import os

def resize(im,new_width):
    width,height=im.size
    ratio=height/width
    new_height=int(ratio*new_width)
    resized_image=im.resize((new_width,new_height))
    return resized_image


files=os.listdir("f1")#list out all the specified files in the folder
extension_list=["jpg","png","jpeg","gif"]

for file in files:
    ext=file.split(".")[-1]
    if ext in extension_list:
        im=Image.open(os.path.join("f1/",file))
        im_resized=resize(im,300)
        # filename=os.path.splitext(file)[0]
        # filepath=os.path.join("f1", f"{filename}.jpg")
        filepath=f"f1/{file}.jpg"
        im_resized.save(filepath)
    
# im=Image.open("f1/wallpaperflare.com_wallpaper (1).jpg")
# im=resize(im,500) 
# im.show()