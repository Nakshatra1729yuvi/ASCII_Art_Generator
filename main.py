import cv2
import numpy as np
import sys

np.set_printoptions(threshold=sys.maxsize, linewidth=np.inf)

img=cv2.imread('tej.jpg')


cv2.imshow('Org',img)

gray_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

h,w=gray_img.shape

gray_img=cv2.resize(gray_img,(200,int(round(200*h/w))))


img_array=np.zeros_like(gray_img)

img_array=img_array.astype(str)

cv2.imshow('Gray',gray_img)

print(gray_img.shape)
# print(gray_img[97,258])

h,w=gray_img.shape

img_array[img_array == '0'] = ' '

cursors=" .,:;isA253hMS#9&@"

def get_cursor(i,j):
    scale=gray_img[i,j]
    cursor_idx=int(round((scale/255)*(len(cursors)-1)))
    return(cursors[cursor_idx])

for i in range(h):
    for j in range(w):
        cursor_symb=get_cursor(i,j)
        img_array[i,j]=cursor_symb
       
        
text="\n".join(" ".join(row) for row in img_array)
print(text)

with open("ascii_art.txt", "w") as f:
    f.write(text)


cv2.waitKey(0)
cv2.destroyAllWindows()

