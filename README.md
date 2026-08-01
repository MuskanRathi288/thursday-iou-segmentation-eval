# Segmentation Evaluation using IoU (Intersection over Union)

Compares a ground-truth segmentation mask against a predicted mask and
computes the **IoU** score, a standard metric for evaluating
segmentation quality.

## How it works

1. Uploads two grayscale images: `ground_truth.png` and
   `prediction.png`.
2. Displays them side by side for a visual sanity check.
3. Binarizes both masks using a threshold of `127`.
4. Computes IoU as `intersection / union` of the two binary masks.
5. Classifies the result:
   - `IoU >= 0.80` → **Excellent Segmentation**
   - `0.60 <= IoU < 0.80` → **Good Segmentation**
   - `IoU < 0.60` → **Segmentation Needs Improvement**

## Usage (Google Colab — recommended)

1. Open [Google Colab](https://colab.research.google.com/).
2. Upload `iou_evaluation.py` or paste its contents into cells.
3. Run the cells in order.
4. When prompted, upload both `ground_truth.png` and `prediction.png`.

## Usage (Local)

```bash
pip install -r requirements.txt
```

Place `ground_truth.png` and `prediction.png` in this folder, then
run:

```bash
python iou_evaluation.py
```

## Output

- Side-by-side plot of the ground truth and prediction masks.
- Console output with the IoU score and a qualitative rating, e.g.:
  ```
  Intersection over Union (IoU): 0.8421
  Excellent Segmentation
  ```

## Notes

- Both images should be single-channel (grayscale) masks where the
  object of interest is bright (white) and the background is dark
  (black), or vice versa — adjust the threshold logic if your masks
  are inverted.
- Both images must be the same dimensions for the mask comparison to
  be valid.

## Requirements

See `requirements.txt`.
