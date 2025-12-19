import cv2
import numpy as np
import random
import time


img = cv2.imread(r'D:\Mobile Robotics\Sem 1\Computer Vision\Excercises\Sheet00\bonn.jpeg')

# ============================================================================
# Exercise 1: Read and Display Image
# ============================================================================
def exercise1():
    print("Exercise 1: Read and Display Image")

    

    
    cv2.imshow('Img', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    height, width, channels = img.shape   # (Height, Width, Channels)``
    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)

    print("Type of Img:", type(img)) # N - Dimensional Array
    print("Exercise 1 completed!\n")
    return img


# ============================================================================
# Exercise 2: HSV Color Space
# ============================================================================
def exercise2(img):
    print("Exercise 2: HSV Color Space")
    
  
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # print("HSV Image:", hsv)
    # cv2.imshow('HSV Image', hsv)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()
   
    h, s, v = cv2.split(hsv)
    print("H Channel Type:\n", cv2.hconcat(h))
    print("S Channel Type:\n", cv2.hconcat(s))    
    print("V Channel Type:\n", cv2.hconcat(v))
    
    
    print("Exercise 2 completed!\n")
    return hsv


# ============================================================================
# Exercise 3: Brightness Adjustment with Loops
# ============================================================================
def exercise3(img):
    print("Exercise 3: Brightness Adjustment with Loops")
    
    result = img.copy()
    
    
    height, width, channels = img.shape
    
    for x in range(height):
        for y in range(width):
            for c in range(channels):
                new_value = result[x, y, c] + 50
                if new_value > 255:
                    new_value = 255
                result[x, y, c] = new_value

    
    combined = cv2.hconcat([img, result])

    cv2.imshow('Original and Brightened_Result', combined)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Exercise 3 completed!\n")
    return result


# ============================================================================
# Exercise 4: Vectorized Brightness Adjustment
# ============================================================================
def exercise4(img):
    print("Exercise 4: Vectorized Brightness Adjustment")
    
    
    start_time_loop = time.time()

    result_loop = img.copy()
    height, width, channels = img.shape
    for x in range(height):
        for y in range(width):
            for c in range(channels):
                new_value = result_loop[x, y, c] + 50
                if new_value > 255:
                    new_value = 255
                result_loop[x, y, c] = new_value

    
    end_time_loop = time.time()
    
    
    start_time_vec = time.time()
    
    result_vec = np.clip(img + 50, 0, 255).astype(np.uint8)
    # result = None
    end_time_vec = time.time()
    

    print(f"Loop-based approach: {end_time_loop - start_time_loop:.4f} seconds")
    print(f"Vectorized approach: {end_time_vec - start_time_vec:.4f} seconds")
    

    # combined_loop = cv2.hconcat([img, result_loop])
    # cv2.imshow('Original and Brightened_Result (Loop)', combined_loop)

    combined_vec = cv2.hconcat([img, result_vec])
    cv2.imshow('Original and Brightened_Result (Vectorized)', combined_vec)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Exercise 4 completed!\n")
    return result_vec


# ============================================================================
# Exercise 5: Extract and Paste Patch (0.5 Points)
# ============================================================================
def exercise5(img):
    print("Exercise 5: Extract and Paste Patch")
    
    patch_size = 32
    patch = img[0:patch_size, 0:patch_size].copy()
    
    img_copy = img.copy()

    height, width, channels = img.shape

    for i in range(3):  
        x = random.randint(0, height - patch_size)
        y = random.randint(0, width - patch_size)
        img_copy[x:x + patch_size, y:y + patch_size] = patch
       

    cv2.imshow('Original Image', img)
    cv2.imshow('Patch Pasted Image', img_copy)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Exercise 5 completed!\n")


# ============================================================================
# Exercise 6: Binary Masking (0.5 Points)
# ============================================================================
def exercise6(img):
    print("Exercise 6: Binary Masking")
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    _, mask = cv2.threshold(gray,128, 255, cv2.THRESH_BINARY)
    
    masked = cv2.bitwise_and(img,img,mask=mask)
    
    cv2.imshow('Original Image', img)
    cv2.imshow('Mask', mask)
    cv2.imshow('Masked Image', masked)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 

    print("Exercise 6 completed!\n")


# ============================================================================
# Exercise 7: Border and Annotations (1 Points)
# ============================================================================
def exercise7(img):
    print("Exercise 7: Border and Annotations")

    bordered = cv2.copyMakeBorder(img,20,20,20,20,cv2.BORDER_CONSTANT,value = [255,0,0])
  
    height, width, channels = bordered.shape

    for i in range(5):
        center_x = random.randint(20, width - 20)
        center_y = random.randint(20, height - 20)

        radius = random.randint(5, 15)
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        thickness = random.randint(1, 3)

        cv2.circle(bordered, (center_x, center_y), radius, color, thickness)

        cv2.imshow('Bordered Image with Annotations', bordered)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
   
    for i in range(5):
        text = f"Label {i+1}"
        org = (
            random.randint(20, width - 100),
            random.randint(20, height - 20)
        )
        font = cv2.FONT_HERSHEY_SIMPLEX
        fontScale = random.uniform(0.5, 1.1)
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        thickness = random.randint(1, 3)
        
        cv2.putText(bordered, text, org, font, fontScale, color, thickness)  

        cv2.imshow('Bordered Image with Annotations', bordered)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    print("Exercise 7 completed!\n")


def main():
    """
    Run all exercises.
    """
    print("=" * 60)
    print("Exercise 0: Introduction to OpenCV")
    print("=" * 60 + "\n")
    
    # Uncomment the exercises you want to run:
    img = exercise1()
    if img is None:
        return
    exercise2(img)
    exercise3(img)
    exercise4(img)
    exercise5(img)
    exercise6(img)
    exercise7(img)
    
    print("=" * 60)
    print("All exercises completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()