import cv2
import matplotlib.pyplot as plt

def phase5_histogram(img_gray):

    print("--- Phase 5: Histogram Processing ---")

    equalized = cv2.equalizeHist(img_gray)

    plt.figure(figsize=(12, 8))
    plt.subplot(2,2,1); plt.imshow(img_gray,  cmap='gray');         plt.title('Original Image')
    plt.subplot(2,2,2); plt.hist(img_gray.ravel(),  bins=256);      plt.title('Original Histogram')
    plt.subplot(2,2,3); plt.imshow(equalized, cmap='gray');         plt.title('Equalized Image')
    plt.subplot(2,2,4); plt.hist(equalized.ravel(), bins=256);      plt.title('Equalized Histogram')
    plt.savefig('images/output/phase5_histogram.png')
    plt.show()

    print("Original  : narrow histogram = low contrast")
    print("Equalized : spread histogram = better contrast")