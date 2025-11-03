"""
Utility functions for Brain Tumor Detection System
Helper functions for data handling, visualization, and analysis
"""

import numpy as np
import json
from pathlib import Path
from typing import Dict, List, Tuple
import math

class DataUtils:
    """Data handling utilities"""
    
    @staticmethod
    def load_nifti_image(file_path: str) -> np.ndarray:
        """Load NIfTI format MRI image"""
        print(f"[DataUtils] Loading NIfTI image: {file_path}")
        # Simulate loading
        image = np.random.rand(512, 512, 50).astype(np.float32)
        print(f"[DataUtils] Image shape: {image.shape}")
        return image
    
    @staticmethod
    def load_image_batch(directory: str) -> Tuple[np.ndarray, List[str]]:
        """Load batch of images from directory"""
        image_dir = Path(directory)
        images = []
        filenames = []
        
        for img_file in image_dir.glob("*"):
            if img_file.suffix in ['.nii', '.jpg', '.png']:
                images.append(np.random.rand(256, 256, 1).astype(np.float32))
                filenames.append(img_file.name)
        
        print(f"[DataUtils] Loaded {len(images)} images")
        return np.array(images), filenames
    
    @staticmethod
    def split_dataset(data: np.ndarray, labels: np.ndarray,
                     train_ratio: float = 0.7,
                     val_ratio: float = 0.15) -> Dict:
        """Split dataset into train, validation, test"""
        n_samples = len(data)
        
        indices = np.random.permutation(n_samples)
        
        train_end = int(n_samples * train_ratio)
        val_end = train_end + int(n_samples * val_ratio)
        
        train_idx = indices[:train_end]
        val_idx = indices[train_end:val_end]
        test_idx = indices[val_end:]
        
        return {
            'train': {'data': data[train_idx], 'labels': labels[train_idx]},
            'val': {'data': data[val_idx], 'labels': labels[val_idx]},
            'test': {'data': data[test_idx], 'labels': labels[test_idx]},
        }

class ImageUtils:
    """Image processing utilities"""
    
    @staticmethod
    def calculate_tumor_area(prediction_mask: np.ndarray,
                           pixel_spacing: float = 1.0) -> float:
        """Calculate tumor area from prediction mask"""
        tumor_pixels = np.count_nonzero(prediction_mask)
        area_mm2 = tumor_pixels * (pixel_spacing ** 2)
        return area_mm2
    
    @staticmethod
    def calculate_tumor_volume(prediction_mask: np.ndarray,
                              slice_thickness: float = 2.0,
                              pixel_spacing: float = 1.0) -> float:
        """Calculate tumor volume from 3D mask"""
        tumor_voxels = np.count_nonzero(prediction_mask)
        volume_mm3 = tumor_voxels * (pixel_spacing ** 2) * slice_thickness
        return volume_mm3
    
    @staticmethod
    def compute_tumor_statistics(prediction_mask: np.ndarray) -> Dict:
        """Compute statistical metrics for tumor"""
        tumor_pixels = prediction_mask[prediction_mask > 0]
        
        if len(tumor_pixels) == 0:
            return {
                'size': 0,
                'mean_intensity': 0,
                'std_intensity': 0,
                'min_intensity': 0,
                'max_intensity': 0,
            }
        
        return {
            'size': len(tumor_pixels),
            'mean_intensity': float(np.mean(tumor_pixels)),
            'std_intensity': float(np.std(tumor_pixels)),
            'min_intensity': float(np.min(tumor_pixels)),
            'max_intensity': float(np.max(tumor_pixels)),
        }

class MetricsUtils:
    """Evaluation metrics utilities"""
    
    @staticmethod
    def calculate_sensitivity(tp: int, fn: int) -> float:
        """Calculate sensitivity (recall)"""
        return tp / (tp + fn) if (tp + fn) > 0 else 0.0
    
    @staticmethod
    def calculate_specificity(tn: int, fp: int) -> float:
        """Calculate specificity"""
        return tn / (tn + fp) if (tn + fp) > 0 else 0.0
    
    @staticmethod
    def calculate_precision(tp: int, fp: int) -> float:
        """Calculate precision"""
        return tp / (tp + fp) if (tp + fp) > 0 else 0.0
    
    @staticmethod
    def calculate_f1_score(precision: float, recall: float) -> float:
        """Calculate F1 score"""
        if precision + recall == 0:
            return 0.0
        return 2 * (precision * recall) / (precision + recall)
    
    @staticmethod
    def calculate_dice_coefficient(pred: np.ndarray, target: np.ndarray) -> float:
        """Calculate Dice coefficient for segmentation"""
        intersection = np.sum(pred * target)
        dice = 2 * intersection / (np.sum(pred) + np.sum(target))
        return float(dice)
    
    @staticmethod
    def calculate_iou(pred: np.ndarray, target: np.ndarray) -> float:
        """Calculate Intersection over Union"""
        intersection = np.sum(pred * target)
        union = np.sum(pred) + np.sum(target) - intersection
        iou = intersection / union if union > 0 else 0.0
        return float(iou)

class ReportUtils:
    """Report generation utilities"""
    
    @staticmethod
    def generate_prediction_report(prediction: Dict,
                                  image_path: str,
                                  additional_metrics: Dict = None) -> str:
        """Generate formatted prediction report"""
        report = []
        report.append("="*70)
        report.append("BRAIN TUMOR DETECTION - ANALYSIS REPORT")
        report.append("="*70)
        report.append(f"\nImage: {image_path}")
        report.append(f"Classification: {prediction['label']}")
        report.append(f"Confidence: {prediction['confidence']:.2%}")
        
        report.append("\nDetailed Scores:")
        for label, score in prediction['all_scores'].items():
            report.append(f"  {label}: {score:.4f}")
        
        if additional_metrics:
            report.append("\nAdditional Metrics:")
            for key, value in additional_metrics.items():
                if isinstance(value, float):
                    report.append(f"  {key}: {value:.4f}")
                else:
                    report.append(f"  {key}: {value}")
        
        report.append("="*70)
        
        return "\n".join(report)
    
    @staticmethod
    def save_report(report: str, output_path: str):
        """Save report to file"""
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            f.write(report)
        print(f"[ReportUtils] Report saved to: {output_path}")

if __name__ == "__main__":
    print("="*60)
    print("Brain Tumor Detection - Utilities")
    print("="*60)
    
    # Test utilities
    print("\n[Test] Data Utils:")
    data = np.random.rand(100, 256, 256, 1)
    labels = np.random.randint(0, 3, 100)
    split = DataUtils.split_dataset(data, labels)
    print(f"  Train: {split['train']['data'].shape}")
    print(f"  Val: {split['val']['data'].shape}")
    print(f"  Test: {split['test']['data'].shape}")
    
    print("\n[Test] Metrics Utils:")
    metrics = MetricsUtils()
    f1 = MetricsUtils.calculate_f1_score(0.85, 0.82)
    print(f"  F1 Score (P=0.85, R=0.82): {f1:.4f}")
