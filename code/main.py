import cv2
import sys
import os

# Finding the functions folders
sys.path.append(os.path.dirname(__file__))

from functions.phase1_acquire   import phase1_acquire
from functions.phase2_sampling  import phase2_sampling
from functions.phase3_transform import phase3_transform
from functions.phase4_intensity import phase4_intensity
from functions.phase5_histogram import phase5_histogram
from functions.phase6_pipeline  import phase6_pipeline


img_rgb  = cv2.imread('images/inputs/Har har har.jpg')
img_rgb  = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)

print("  Smart Image Enhancement System   ")

phase1_acquire(img_rgb, img_gray)
phase2_sampling(img_gray)
phase3_transform(img_gray)
phase4_intensity(img_gray)
phase5_histogram(img_gray)
phase6_pipeline('images/inputs/Har har har.jpg')

print("\n All phases complete.")
print(" Results saved in images/output/")