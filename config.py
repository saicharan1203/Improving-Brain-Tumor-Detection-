"""
Configuration file for Brain Tumor Detection System
Centralized settings for preprocessing, model, and inference
"""

from pathlib import Path
from typing import Dict

class Config:
    """Global configuration"""
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    MODELS_DIR = PROJECT_ROOT / "models"
    OUTPUT_DIR = PROJECT_ROOT / "output"
    SCRIPTS_DIR = PROJECT_ROOT / "scripts"
    
    # Ensure directories exist
    for dir_path in [DATA_DIR, MODELS_DIR, OUTPUT_DIR]:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # Image preprocessing settings
    class Preprocessing:
        TARGET_SIZE = (256, 256)
        INPUT_CHANNELS = 1
        NORMALIZE = True
        SKULL_STRIP = True
        
        # Data augmentation
        AUGMENTATION_ENABLED = True
        ROTATION_RANGE = 20
        FLIP_HORIZONTAL = True
        FLIP_VERTICAL = False
        NOISE_STDDEV = 0.01
    
    # Model settings
    class Model:
        ARCHITECTURE = "MSCNN"
        INPUT_SHAPE = (256, 256, 1)
        NUM_CLASSES = 3
        CLASS_NAMES = {
            0: 'Normal (No Tumor)',
            1: 'Benign Tumor',
            2: 'Malignant Tumor'
        }
    
    # Training settings
    class Training:
        EPOCHS = 20
        BATCH_SIZE = 32
        VALIDATION_SPLIT = 0.2
        TEST_SPLIT = 0.1
        
        # Optimizer
        OPTIMIZER = 'adam'
        LEARNING_RATE = 0.001
        
        # Loss and metrics
        LOSS = 'categorical_crossentropy'
        METRICS = ['accuracy', 'precision', 'recall']
    
    # Data paths
    class Paths:
        TRAIN_DATA = CONFIG.DATA_DIR / "train"
        TEST_DATA = CONFIG.DATA_DIR / "test"
        VAL_DATA = CONFIG.DATA_DIR / "validation"
        
        MODEL_PATH = CONFIG.MODELS_DIR / "brain_tumor_mscnn.h5"
        RESULTS_PATH = CONFIG.OUTPUT_DIR / "results"
    
    # Logging
    class Logging:
        LOG_LEVEL = "INFO"
        LOG_FILE = CONFIG.OUTPUT_DIR / "brain_tumor_detection.log"
        SAVE_LOGS = True
    
    @staticmethod
    def get_config_summary() -> Dict:
        """Get configuration summary"""
        return {
            'preprocessing': {
                'target_size': Config.Preprocessing.TARGET_SIZE,
                'normalize': Config.Preprocessing.NORMALIZE,
                'skull_strip': Config.Preprocessing.SKULL_STRIP,
            },
            'model': {
                'architecture': Config.Model.ARCHITECTURE,
                'input_shape': Config.Model.INPUT_SHAPE,
                'num_classes': Config.Model.NUM_CLASSES,
            },
            'training': {
                'epochs': Config.Training.EPOCHS,
                'batch_size': Config.Training.BATCH_SIZE,
                'learning_rate': Config.Training.LEARNING_RATE,
            },
            'paths': {
                'data_dir': str(Config.DATA_DIR),
                'models_dir': str(Config.MODELS_DIR),
                'output_dir': str(Config.OUTPUT_DIR),
            }
        }

if __name__ == "__main__":
    print("="*60)
    print("Brain Tumor Detection Configuration")
    print("="*60)
    
    config_summary = Config.get_config_summary()
    
    for section, settings in config_summary.items():
        print(f"\n{section.upper()}:")
        for key, value in settings.items():
            print(f"  {key}: {value}")

# Create a module-level config instance for easy importing
CONFIG = Config()
