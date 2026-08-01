"""
Segmentation Evaluation using Intersection over Union (IoU)
--------------------------------------------------------------
Compares a ground-truth segmentation mask against a predicted
segmentation mask and reports the IoU score along with a qualitative
performance rating.
"""

# ============================================================
# Step 1: Import Libraries
# ============================================================
import cv2
import numpy as np
import matplotlib.pyplot as plt

try:
    from google.colab import files
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

# ============================================================
# Step 2: Upload Images
# ============================================================
# Run this cell and upload two images:
#   ground_truth.png
#   prediction.png
if IN_COLAB:
    uploaded = files.upload()
    gt_path = "ground_truth.png"
    pred_path = "prediction.png"
else:
    # If running locally, place both images in this folder.
    gt_path = "ground_truth.png"
    pred_path = "prediction.png"

# ============================================================
# Step 3: Read Images
# ============================================================
ground_truth = cv2.imread(gt_path, 0)
prediction = cv2.imread(pred_path, 0)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(ground_truth, cmap="gray")
plt.title("Ground Truth")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(prediction, cmap="gray")
plt.title("Prediction")
plt.axis("off")

plt.show()

# ============================================================
# Step 4: Convert to Binary Masks
# ============================================================
ground_truth = (ground_truth > 127).astype(np.uint8)
prediction = (prediction > 127).astype(np.uint8)

# ============================================================
# Step 5: Calculate IoU
# ============================================================
intersection = np.logical_and(ground_truth, prediction)
union = np.logical_or(ground_truth, prediction)
iou = np.sum(intersection) / np.sum(union)

print("Intersection over Union (IoU):", round(iou, 4))

# ============================================================
# Step 6: Performance Rating
# ============================================================
if iou >= 0.80:
    print("Excellent Segmentation")
elif iou >= 0.60:
    print("Good Segmentation")
else:
    print("Segmentation Needs Improvement")
