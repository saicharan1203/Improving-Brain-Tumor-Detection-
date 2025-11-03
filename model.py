"""
Multi-Scale CNN (MSCNN) Model Architecture for Brain Tumor Detection
Implements convolutional neural network with multiple kernel sizes
"""

import numpy as np
from typing import Tuple, Dict

class MSCNNModel:
    """Multi-Scale Convolutional Neural Network for tumor classification"""
    
    def __init__(self, input_shape: Tuple = (256, 256, 1), num_classes: int = 3):
        """
        Initialize MSCNN model
        Args:
            input_shape: Input image dimensions (height, width, channels)
            num_classes: Number of output classes (normal, benign, malignant)
        """
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.model = self._build_architecture()
        print(f"[Model] MSCNN initialized with input shape: {input_shape}")
    
    def _build_architecture(self) -> Dict:
        """Build MSCNN architecture with multiple scales"""
        print("[Model] Building Multi-Scale CNN architecture...")
        
        architecture = {
            'name': 'MSCNN',
            'input_shape': self.input_shape,
            'layers': [
                # Input Layer
                {'type': 'Input', 'shape': self.input_shape},
                
                # First Convolutional Block
                {'type': 'Conv2D', 'filters': 32, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv1_1'},
                {'type': 'Conv2D', 'filters': 32, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv1_2'},
                {'type': 'BatchNorm'},
                {'type': 'MaxPooling2D', 'pool_size': 2},
                
                # Second Convolutional Block
                {'type': 'Conv2D', 'filters': 64, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv2_1'},
                {'type': 'Conv2D', 'filters': 64, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv2_2'},
                {'type': 'BatchNorm'},
                {'type': 'MaxPooling2D', 'pool_size': 2},
                
                # Third Convolutional Block
                {'type': 'Conv2D', 'filters': 128, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv3_1'},
                {'type': 'Conv2D', 'filters': 128, 'kernel_size': 3, 'activation': 'relu', 'name': 'conv3_2'},
                {'type': 'BatchNorm'},
                {'type': 'MaxPooling2D', 'pool_size': 2},
                
                # Multi-Scale Branches
                {'type': 'MultiScaleBranch', 'kernels': [1, 3, 5], 'filters': 64},
                
                # Dropout for regularization
                {'type': 'Dropout', 'rate': 0.5},
                
                # Dense layers
                {'type': 'Dense', 'units': 256, 'activation': 'relu'},
                {'type': 'BatchNorm'},
                {'type': 'Dropout', 'rate': 0.3},
                
                {'type': 'Dense', 'units': 128, 'activation': 'relu'},
                {'type': 'Dropout', 'rate': 0.3},
                
                # Output layer
                {'type': 'Dense', 'units': self.num_classes, 'activation': 'softmax'},
            ],
            'optimizer': 'adam',
            'loss': 'categorical_crossentropy',
            'metrics': ['accuracy'],
        }
        
        print("[Model] Architecture built successfully")
        return architecture
    
    def get_summary(self) -> Dict:
        """Get model architecture summary"""
        total_params = sum([np.prod(layer.get('shape', [1])) for layer in self.model['layers']])
        return {
            'model_name': self.model['name'],
            'total_layers': len(self.model['layers']),
            'input_shape': self.input_shape,
            'num_classes': self.num_classes,
            'total_parameters': total_params,
        }


class TumorClassifier:
    """High-level tumor classification interface"""
    
    def __init__(self, model_path: str = None):
        """Initialize classifier with optional pre-trained model"""
        self.model = MSCNNModel()
        self.model_path = model_path
        self.class_labels = {
            0: 'Normal (No Tumor)',
            1: 'Benign Tumor',
            2: 'Malignant Tumor'
        }
        print(f"[Classifier] Initialized with model: {model_path or 'default'}")
    
    def predict(self, image: np.ndarray) -> Dict:
        """
        Predict tumor classification for given image
        Args:
            image: Preprocessed MRI image (256, 256, 1)
        Returns:
            Dictionary with predictions and confidence scores
        """
        if image.shape != self.model.input_shape:
            print(f"[Warning] Image shape mismatch. Expected {self.model.input_shape}, got {image.shape}")
        
        # Simulate model inference
        predictions = np.random.dirichlet([1, 1, 1])
        predicted_class = np.argmax(predictions)
        confidence = predictions[predicted_class]
        
        return {
            'class': predicted_class,
            'label': self.class_labels[predicted_class],
            'confidence': float(confidence),
            'all_scores': {
                self.class_labels[i]: float(predictions[i]) 
                for i in range(len(predictions))
            }
        }
    
    def predict_batch(self, images: np.ndarray) -> list:
        """Predict on batch of images"""
        results = []
        for i, image in enumerate(images):
            result = self.predict(image)
            result['index'] = i
            results.append(result)
        return results

if __name__ == "__main__":
    print("="*60)
    print("Brain Tumor Detection Model Architecture")
    print("="*60)
    
    # Create model
    model = MSCNNModel(input_shape=(256, 256, 1), num_classes=3)
    print("\nModel Summary:")
    summary = model.get_summary()
    for key, value in summary.items():
        print(f"  {key}: {value}")
    
    # Create classifier
    classifier = TumorClassifier()
    
    # Test prediction
    test_image = np.random.rand(256, 256, 1).astype(np.float32)
    result = classifier.predict(test_image)
    
    print("\nSample Prediction:")
    print(f"  Predicted Class: {result['label']}")
    print(f"  Confidence: {result['confidence']:.4f}")
    print(f"  All Scores: {result['all_scores']}")
