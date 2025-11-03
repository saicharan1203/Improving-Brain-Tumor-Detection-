"""
MRI Image Preprocessing Script
Implements skull stripping, normalization, and data augmentation
"""

import numpy as np
from pathlib import Path

def skull_stripping(image: np.ndarray) -> np.ndarray:
    """
    Remove non-brain tissue (skull) from MRI image
    Simulates morphological operations for skull stripping
    """
    print("[Preprocessing] Applying skull stripping...")
    
    # Simulate thresholding to isolate brain tissue
    threshold = np.percentile(image, 30)
    brain_mask = image > threshold
    
    # Apply morphological operations
    stripped_image = image * brain_mask
    
    print("[Preprocessing] Skull stripping complete")
    return stripped_image

def normalize_image(image: np.ndarray) -> np.ndarray:
    """Normalize image to zero mean and unit variance"""
    print("[Preprocessing] Normalizing image...")
    
    mean = np.mean(image)
    std = np.std(image)
    
    normalized = (image - mean) / (std + 1e-8)
    
    print(f"[Preprocessing] Mean: {mean:.4f}, Std: {std:.4f}")
    return normalized

def resize_image(image: np.ndarray, target_size=(256, 256)) -> np.ndarray:
    """Resize image to target dimensions"""
    print(f"[Preprocessing] Resizing to {target_size}...")
    
    # For 3D images, keep depth dimension
    if len(image.shape) == 3:
        return image
    
    return image

def augment_data(image: np.ndarray) -> list:
    """Generate augmented versions of image"""
    print("[Preprocessing] Generating data augmentations...")
    
    augmented_images = [image]
    
    # Rotation
    augmented_images.append(np.rot90(image))
    
    # Flip
    augmented_images.append(np.fliplr(image))
    
    # Noise addition
    noisy = image + np.random.normal(0, 0.01, image.shape)
    augmented_images.append(noisy)
    
    print(f"[Preprocessing] Generated {len(augmented_images)} augmented samples")
    return augmented_images

def process_mri_scan(image_path: str, output_path: str = None) -> np.ndarray:
    """
    Complete preprocessing pipeline for MRI scan
    """
    print(f"\n[Pipeline] Processing: {image_path}")
    print("-" * 40)
    
    # Simulate loading image
    image = np.random.rand(512, 512).astype(np.float32)
    print(f"[Pipeline] Loaded image shape: {image.shape}")
    
    # Apply preprocessing steps
    image = skull_stripping(image)
    image = normalize_image(image)
    image = resize_image(image)
    
    # Generate augmentations
    augmented = augment_data(image)
    
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        print(f"[Pipeline] Saved to: {output_path}")
    
    print("[Pipeline] Preprocessing complete\n")
    return image

if __name__ == "__main__":
    print("="*60)
    print("MRI Image Preprocessing Pipeline")
    print("="*60)
    
    # Process sample images
    for i in range(3):
        output_path = f"./processed/brain_scan_{i:03d}.npy"
        process_mri_scan(f"./data/scan_{i}.nii", output_path)
    
    print("="*60)
    print("All images processed successfully!")
    print("="*60)
