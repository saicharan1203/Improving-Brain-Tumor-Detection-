"""
Brain Tumor Detection Inference Engine
Loads pre-trained model and performs predictions on MRI images
"""

import numpy as np
from pathlib import Path
import json
from datetime import datetime
from model import TumorClassifier

class InferenceEngine:
    """Handles model inference and result management"""
    
    def __init__(self, model_path: str = None):
        """Initialize inference engine"""
        self.classifier = TumorClassifier(model_path)
        self.results_history = []
        print("[Inference] Engine initialized")
    
    def process_image(self, image_path: str) -> Dict:
        """
        Process single MRI image for tumor detection
        Args:
            image_path: Path to MRI image file
        Returns:
            Inference result with predictions and metadata
        """
        print(f"\n[Inference] Processing: {image_path}")
        print("-" * 40)
        
        # Simulate loading and preprocessing
        image = np.random.rand(256, 256, 1).astype(np.float32)
        
        # Get prediction
        prediction = self.classifier.predict(image)
        
        # Create result object
        result = {
            'timestamp': datetime.now().isoformat(),
            'image_path': image_path,
            'image_shape': image.shape,
            'prediction': prediction,
            'tumor_detected': prediction['class'] > 0,
            'severity': self._assess_severity(prediction)
        }
        
        self.results_history.append(result)
        
        # Display results
        self._display_result(result)
        
        return result
    
    def _assess_severity(self, prediction: Dict) -> str:
        """Assess tumor severity based on predictions"""
        class_id = prediction['class']
        confidence = prediction['confidence']
        
        if class_id == 0:
            return 'No Tumor'
        elif class_id == 1:
            return 'Low (Benign)' if confidence > 0.7 else 'Moderate (Benign)'
        else:
            if confidence > 0.85:
                return 'Critical (Highly Malignant)'
            elif confidence > 0.65:
                return 'High (Malignant)'
            else:
                return 'Moderate (Potentially Malignant)'
    
    def _display_result(self, result: Dict):
        """Display formatted inference result"""
        pred = result['prediction']
        print(f"[Result] Tumor Detected: {result['tumor_detected']}")
        print(f"[Result] Classification: {pred['label']}")
        print(f"[Result] Confidence: {pred['confidence']:.4f}")
        print(f"[Result] Severity: {result['severity']}")
        print("[Result] Confidence Scores:")
        for label, score in pred['all_scores'].items():
            print(f"  - {label}: {score:.4f}")
    
    def process_batch(self, image_dir: str, output_dir: str = None) -> list:
        """
        Process batch of images from directory
        Args:
            image_dir: Directory containing MRI images
            output_dir: Directory to save results
        Returns:
            List of inference results
        """
        print(f"\n[Batch Processing] Processing images from: {image_dir}")
        
        results = []
        image_extensions = ['.nii', '.nii.gz', '.jpg', '.png']
        
        image_dir = Path(image_dir)
        image_files = []
        
        for ext in image_extensions:
            image_files.extend(image_dir.glob(f"*{ext}"))
        
        print(f"[Batch Processing] Found {len(image_files)} images")
        
        for i, img_path in enumerate(image_files, 1):
            print(f"\n[Batch Processing] Image {i}/{len(image_files)}")
            result = self.process_image(str(img_path))
            results.append(result)
        
        if output_dir:
            self._save_batch_results(results, output_dir)
        
        return results
    
    def _save_batch_results(self, results: list, output_dir: str):
        """Save batch processing results to file"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        results_file = output_path / f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        # Convert results to JSON-serializable format
        json_results = []
        for result in results:
            json_results.append({
                'timestamp': result['timestamp'],
                'image_path': result['image_path'],
                'tumor_detected': result['tumor_detected'],
                'prediction': result['prediction'],
                'severity': result['severity']
            })
        
        with open(results_file, 'w') as f:
            json.dump(json_results, f, indent=2)
        
        print(f"\n[Saving] Results saved to: {results_file}")
    
    def get_statistics(self) -> Dict:
        """Get statistics from processing history"""
        if not self.results_history:
            return {}
        
        tumor_count = sum(1 for r in self.results_history if r['tumor_detected'])
        normal_count = len(self.results_history) - tumor_count
        
        confidence_scores = [r['prediction']['confidence'] for r in self.results_history]
        avg_confidence = np.mean(confidence_scores)
        
        return {
            'total_processed': len(self.results_history),
            'tumors_detected': tumor_count,
            'normal_cases': normal_count,
            'detection_rate': tumor_count / len(self.results_history),
            'average_confidence': avg_confidence,
            'max_confidence': max(confidence_scores),
            'min_confidence': min(confidence_scores)
        }

if __name__ == "__main__":
    print("="*60)
    print("Brain Tumor Detection - Inference Engine")
    print("="*60)
    
    # Initialize inference engine
    engine = InferenceEngine()
    
    # Process single image
    result = engine.process_image("./sample_mri.nii")
    
    # Show statistics
    stats = engine.get_statistics()
    print("\n" + "="*60)
    print("Processing Statistics:")
    print("="*60)
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"{key}: {value:.4f}")
        else:
            print(f"{key}: {value}")
