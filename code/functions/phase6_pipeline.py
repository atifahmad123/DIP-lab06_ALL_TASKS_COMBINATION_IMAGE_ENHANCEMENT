import cv2
import numpy as np
import matplotlib.pyplot as plt

def phase6_pipeline(input_path):

    print("--- Phase 6: Final Integrated Pipeline ---")

    # Step 1: Load and convert
    img = cv2.imread(input_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Step 2: Gamma correction
    gamma_corrected = ((gray.astype(float)/255)**0.5 * 255).astype('uint8')

    # Step 3: Log transformation
    f = gamma_corrected.astype(float)
    log_enhanced = (255 / np.log(1 + f.max()) * np.log(1 + f)).astype('uint8')

    # Step 4: Histogram equalization
    enhanced = cv2.equalizeHist(log_enhanced)

    # Display
    plt.figure(figsize=(12, 4))
    plt.subplot(1,3,1); plt.imshow(gray,         cmap='gray'); plt.title('Input')
    plt.subplot(1,3,2); plt.imshow(log_enhanced, cmap='gray'); plt.title('Gamma + Log')
    plt.subplot(1,3,3); plt.imshow(enhanced,     cmap='gray'); plt.title('Final Enhanced')
    plt.savefig('images/output/final_output.png')
    plt.show()

    print("Saved: images/output/final_output.png")
    return enhanced