from PIL import Image
import matplotlib.pyplot as plt
#
# To use program Convert file into archive like(.zip,.tar.gz)
# Program convert raw data to image
#
#------------------- Decode -----------------------------
# for image to raw data use following command in linux
#
# convert -depth 8 img_file rgb:temp_file
# cat temp_file > orignal_file

def raw_to_img(file_path,width=512):
    """ Convert RAW data to png image """
    file_name = file_path.split("/")[-1].split('.')[0]
    file = open(file_path,'rb').read()
    size = len(img)
    rgb = 3
    w = width
    append = 0
    if size % (rgb*w) != 0:
        append = (rgb*w) - (size%(rgb*w))
    file += bytes(append)
    size += append

    h = int(size/(rgb*w))
    img = Image.frombytes("RGB",(w,h),file)
    img.save(file_name+".png")

if __name__=="__main__":
    file_path = input("Enter File path\n")
    raw_to_img(file_path)
