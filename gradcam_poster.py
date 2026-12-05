import numpy as np
import torch
import torch.nn.functional as F
from torchvision import models, transforms
from PIL import Image
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load pretrained model
# -----------------------------
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
model.eval()

# -----------------------------
# 2. Image preprocessing
# -----------------------------
image_path = "input.jpg"

preprocess = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

original_image = Image.open(image_path).convert("RGB")
input_tensor = preprocess(original_image).unsqueeze(0)

# -----------------------------
# 3. Hooks to capture features and gradients
# -----------------------------
features = None
gradients = None

def forward_hook(module, input, output):
    global features
    features = output.detach()

def backward_hook(module, grad_input, grad_output):
    global gradients
    gradients = grad_output[0].detach()

# Last convolutional block in ResNet-50
target_layer = model.layer4[2].conv3

forward_handle = target_layer.register_forward_hook(forward_hook)
backward_handle = target_layer.register_full_backward_hook(backward_hook)

# -----------------------------
# 4. Forward pass
# -----------------------------
output = model(input_tensor)
pred_class = output.argmax(dim=1).item()

# -----------------------------
# 5. Backward pass for predicted class
# -----------------------------
model.zero_grad()
score = output[0, pred_class]
score.backward()

# Remove hooks
forward_handle.remove()
backward_handle.remove()

# -----------------------------
# 6. Compute Grad-CAM
# -----------------------------
# gradients shape: [1, C, H, W]
# features shape:  [1, C, H, W]

pooled_gradients = gradients.mean(dim=[0, 2, 3])  # [C]
feature_map = features[0]  # [C, H, W]

for i in range(feature_map.shape[0]):
    feature_map[i] *= pooled_gradients[i]

cam = feature_map.mean(dim=0).cpu().numpy()
cam = np.maximum(cam, 0)  # ReLU
cam = cam / (cam.max() + 1e-8)

# Resize CAM to original image size
cam_img = Image.fromarray(np.uint8(cam * 255)).resize(original_image.size, Image.BILINEAR)
cam = np.array(cam_img) / 255.0

# -----------------------------
# 7. Create heatmap overlay
# -----------------------------
orig_np = np.array(original_image).astype(np.float32) / 255.0

# Use matplotlib colormap
cmap = plt.get_cmap("jet")
heatmap = cmap(cam)[:, :, :3]  # RGB only

alpha = 0.4
overlay = (1 - alpha) * orig_np + alpha * heatmap
overlay = np.clip(overlay, 0, 1)

# -----------------------------
# 8. Plot final poster-ready figure
# -----------------------------
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(orig_np)
axes[0].set_title("Original Image", fontsize=14)
axes[0].axis("off")

axes[1].imshow(cam, cmap="jet")
axes[1].set_title("Grad-CAM Heatmap", fontsize=14)
axes[1].axis("off")

axes[2].imshow(overlay)
axes[2].set_title("Overlay", fontsize=14)
axes[2].axis("off")

plt.tight_layout()
plt.savefig("gradcam_result.png", dpi=300, bbox_inches="tight")
plt.show()

print(f"Predicted class index: {pred_class}")
print("Saved: gradcam_result.png")
