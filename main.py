"""
Main execution script for Brain Tumor Detection System
Orchestrates preprocessing, training, and inference pipelines
"""

import sys
from pathlib import Path
import argparse
import numpy as np

from preprocess import process_mri_scan, skull_stripping, normalize_image
from model import MSCNNModel, TumorClassifier
from train_model import load_dataset, train_model, evaluate_model, save_model
from inference import InferenceEngine
from config import Config

def print_header(title: str):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def run_preprocessing_pipeline():
    """Run data preprocessing pipeline"""
    print_header("PREPROCESSING PIPELINE")
    
    print("[Main] Starting preprocessing...")
    
    # Create sample data directory
    data_dir = Config.DATA_DIR / "raw"
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Process sample images
    sample_images = 3
    for i in range(sample_images):
        image_path = data_dir / f"brain_scan_{i:03d}.nii"
        output_path = Config.DATA_DIR / f"processed_scan_{i:03d}.npy"
        
        print(f"\n[Main] Processing image {i+1}/{sample_images}")
        process_mri_scan(str(image_path), str(output_path))
    
    print("\n[Main] Preprocessing complete")

def run_training_pipeline():
    """Run model training pipeline"""
    print_header("TRAINING PIPELINE")
    
    print("[Main] Loading dataset...")
    X_train, y_train, X_test, y_test = load_dataset(str(Config.DATA_DIR))
    
    print("[Main] Building model...")
    model = MSCNNModel(
        input_shape=Config.Model.INPUT_SHAPE,
        num_classes=Config.Model.NUM_CLASSES
    )
    
    print("[Main] Training model...")
    results = train_model(
        X_train, y_train, X_test, y_test,
        epochs=Config.Training.EPOCHS,
        batch_size=Config.Training.BATCH_SIZE
    )
    
    print("[Main] Evaluating model...")
    metrics = evaluate_model(results, X_test, y_test)
    
    print("[Main] Saving model...")
    save_model(str(Config.Paths.MODEL_PATH))
    
    print("\n[Main] Training pipeline complete")
    return metrics

def run_inference_pipeline(image_path: str = None):
    """Run inference pipeline"""
    print_header("INFERENCE PIPELINE")
    
    print("[Main] Initializing inference engine...")
    engine = InferenceEngine(str(Config.Paths.MODEL_PATH))
    
    if image_path:
        print(f"\n[Main] Processing image: {image_path}")
        result = engine.process_image(image_path)
    else:
        print("\n[Main] Processing batch from data directory...")
        results = engine.process_batch(
            str(Config.DATA_DIR),
            str(Config.Paths.RESULTS_PATH)
        )
    
    # Display statistics
    stats = engine.get_statistics()
    print("\n[Main] Processing Statistics:")
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.4f}")
        else:
            print(f"  {key}: {value}")
    
    print("\n[Main] Inference pipeline complete")

def run_full_pipeline():
    """Run complete pipeline"""
    print_header("COMPLETE BRAIN TUMOR DETECTION PIPELINE")
    
    print("[Main] Configuration Summary:")
    config = Config.get_config_summary()
    for section, settings in config.items():
        print(f"\n  {section.upper()}:")
        for key, value in settings.items():
            print(f"    {key}: {value}")
    
    # Run stages
    run_preprocessing_pipeline()
    metrics = run_training_pipeline()
    run_inference_pipeline()
    
    print_header("PIPELINE COMPLETE")
    print("[Main] All stages completed successfully!")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Brain Tumor Detection System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --preprocess              # Run preprocessing only
  python main.py --train                   # Run training only
  python main.py --infer --image test.nii  # Run inference on single image
  python main.py --full                    # Run complete pipeline
        """
    )
    
    parser.add_argument('--preprocess', action='store_true',
                        help='Run preprocessing pipeline')
    parser.add_argument('--train', action='store_true',
                        help='Run training pipeline')
    parser.add_argument('--infer', action='store_true',
                        help='Run inference pipeline')
    parser.add_argument('--image', type=str, default=None,
                        help='Path to MRI image for inference')
    parser.add_argument('--full', action='store_true',
                        help='Run complete pipeline')
    
    args = parser.parse_args()
    
    # If no arguments, show help
    if not any([args.preprocess, args.train, args.infer, args.full]):
        parser.print_help()
        return
    
    # Run selected pipeline
    if args.full:
        run_full_pipeline()
    else:
        if args.preprocess:
            run_preprocessing_pipeline()
        if args.train:
            run_training_pipeline()
        if args.infer:
            run_inference_pipeline(args.image)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[Error] {str(e)}")
        print("[Error] Pipeline failed")
        sys.exit(1)
