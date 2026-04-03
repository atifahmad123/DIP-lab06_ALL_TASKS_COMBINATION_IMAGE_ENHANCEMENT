import matplotlib.pyplot as plt

def phase1_acquire(img_rgb, img_gray):

    print("--- Phase 1: Image Acquisition ---")

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1); plt.imshow(img_rgb);              plt.title('Original RGB')
    plt.subplot(1, 2, 2); plt.imshow(img_gray, cmap='gray'); plt.title('Grayscale')
    plt.savefig('images/output/phase1_display.png')
    plt.show()

    print("Resolution :", img_gray.shape)
    print("Data type  :", img_gray.dtype)
    print("Top-left 5x5 pixels:\n", img_gray[:5, :5])