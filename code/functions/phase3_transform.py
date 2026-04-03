import cv2
import numpy as np
import matplotlib.pyplot as plt

def phase3_transform(img_gray):

    print("--- Phase 3: Geometric Transformations ---")

    h, w = img_gray.shape

    # Rotations
    angles = [30, 45, 60, 90, 120, 150, 180]
    plt.figure(figsize=(20, 3))
    for i, angle in enumerate(angles):
        M = cv2.getRotationMatrix2D((w//2, h//2), angle, 1.0)
        rotated = cv2.warpAffine(img_gray, M, (w, h))
        plt.subplot(1, 7, i+1)
        plt.imshow(rotated, cmap='gray')
        plt.title(f'{angle}°')
        plt.axis('off')
    plt.savefig('images/output/phase3_rotation.png')
    plt.show()

    # Translation and Shearing
    M_trans = np.float32([[1, 0, 30], [0, 1, 50]])
    M_shear = np.float32([[1, 0.2, 0], [0, 1, 0]])
    translated = cv2.warpAffine(img_gray, M_trans, (w, h))
    sheared    = cv2.warpAffine(img_gray, M_shear, (w, h))

    plt.figure(figsize=(10, 3))
    plt.subplot(1,3,1); plt.imshow(img_gray,   cmap='gray'); plt.title('Original')
    plt.subplot(1,3,2); plt.imshow(translated, cmap='gray'); plt.title('Translated')
    plt.subplot(1,3,3); plt.imshow(sheared,    cmap='gray'); plt.title('Sheared')
    plt.savefig('images/output/phase3_trans_shear.png')
    plt.show()

    # Inverse transformation
    M_90  = cv2.getRotationMatrix2D((w//2, h//2),  90, 1.0)
    M_inv = cv2.getRotationMatrix2D((w//2, h//2), -90, 1.0)
    r90      = cv2.warpAffine(img_gray, M_90,  (w, h))
    restored = cv2.warpAffine(r90,      M_inv, (w, h))

    plt.figure(figsize=(10, 3))
    plt.subplot(1,3,1); plt.imshow(img_gray, cmap='gray'); plt.title('Original')
    plt.subplot(1,3,2); plt.imshow(r90,      cmap='gray'); plt.title('Rotated 90°')
    plt.subplot(1,3,3); plt.imshow(restored, cmap='gray'); plt.title('Restored')
    plt.savefig('images/output/phase3_inverse.png')
    plt.show()