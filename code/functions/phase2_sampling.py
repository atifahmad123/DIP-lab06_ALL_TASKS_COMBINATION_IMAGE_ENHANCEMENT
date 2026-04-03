import cv2
import matplotlib.pyplot as plt

def phase2_sampling(img_gray):

    print("--- Phase 2: Sampling & Quantization ---")

    h, w = img_gray.shape
    scales = [0.25, 0.5, 1.0, 1.5, 2.0]

    # Sampling
    plt.figure(figsize=(15, 3))
    for i, s in enumerate(scales):
        resized = cv2.resize(img_gray, (int(w*s), int(h*s)))
        plt.subplot(1, 5, i+1)
        plt.imshow(resized, cmap='gray')
        plt.title(f'{s}x')
        plt.axis('off')
    plt.savefig('images/output/phase2_sampling.png')
    plt.show()

    # Quantization
    plt.figure(figsize=(10, 3))
    for i, bits in enumerate([8, 4, 2]):
        factor = 256 // (2**bits)
        q = (img_gray // factor) * factor
        plt.subplot(1, 3, i+1)
        plt.imshow(q, cmap='gray')
        plt.title(f'{bits}-bit')
        plt.axis('off')
    plt.savefig('images/output/phase2_quantization.png')
    plt.show()

    # Comparison table
    print(f"\n{'Scale':<10} {'Resolution':<20} {'Quality'}")
    obs = ['Very blurry', 'Blurry', 'Original', 'Upscaled', 'Very upscaled']
    for s, o in zip(scales, obs):
        print(f"{s:<10} {str(int(w*s))+'x'+str(int(h*s)):<20} {o}")