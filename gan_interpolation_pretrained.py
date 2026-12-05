import torch
import matplotlib.pyplot as plt
import numpy as np

# -----------------------------
# SETTINGS
# -----------------------------
device = "cpu"
latent_dim = 100
num_steps = 8
output_path = "gan_interpolation_pretrained.png"

# -----------------------------
# LOAD PRETRAINED DCGAN GENERATOR
# -----------------------------
# This requires internet access the first time.
model = torch.hub.load(
    "pytorch/vision:v0.10.0",
    "dcgan",
    pretrained=True
)
model.eval().to(device)

# -----------------------------
# SAMPLE LATENT VECTORS
# -----------------------------
z1 = torch.randn(1, latent_dim, 1, 1, device=device)
z2 = torch.randn(1, latent_dim, 1, 1, device=device)

alphas = torch.linspace(0, 1, num_steps, device=device)
images = []

# -----------------------------
# GENERATE INTERPOLATION
# -----------------------------
with torch.no_grad():
    for a in alphas:
        z = (1 - a) * z1 + a * z2
        img = model(z)[0]
        img = (img + 1) / 2
        img = img.permute(1, 2, 0).cpu().numpy()
        img = np.clip(img, 0, 1)
        images.append(img)

# -----------------------------
# PLOT
# -----------------------------
fig, axes = plt.subplots(1, num_steps, figsize=(16, 3))
for i, img in enumerate(images):
    axes[i].imshow(img)
    axes[i].set_title(f"t={i/(num_steps-1):.2f}", fontsize=11)
    axes[i].axis("off")

plt.tight_layout()
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.show()

print(f"Saved: {output_path}")
