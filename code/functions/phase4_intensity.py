import numpy as np
import matplotlib.pyplot as plt

def phase4_intensity(img_gray):

    print("--- Phase 4: Intensity Transformations ---")

    f = img_gray.astype(float)

    negative = (255 - img_gray).astype('uint8')
    log_img  = (255 / np.log(1 + f.max()) * np.log(1 + f)).astype('uint8')
    gamma_05 = ((f/255)**0.5 * 255).astype('uint8')
    gamma_15 = ((f/255)**1.5 * 255).astype('uint8')

    imgs   = [img_gray, negative, log_img, gamma_05, gamma_15]
    titles = ['Original', 'Negative', 'Log', 'Gamma=0.5', 'Gamma=1.5']

    plt.figure(figsize=(15, 3))
    for i, (im, t) in enumerate(zip(imgs, titles)):
        plt.subplot(1, 5, i+1)
        plt.imshow(im, cmap='gray')
        plt.title(t)
        plt.axis('off')
    plt.savefig('images/output/phase4_intensity.png')
    plt.show()

    print("Best for Brightening        : Gamma = 0.5")
    print("Best for Highlighting detail: Log Transform")