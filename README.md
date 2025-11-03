# Brain Tumor Detection System

A comprehensive machine learning system for detecting and classifying brain tumors from MRI images using Multi-Scale Convolutional Neural Networks (MSCNN).

## System Architecture

### Components

1. **Data Preprocessing** (`preprocess.py`)
   - Skull stripping (removes non-brain tissue)
   - Image normalization
   - Data augmentation (rotation, flip, noise)

2. **Model Architecture** (`model.py`)
   - MSCNN (Multi-Scale CNN) with multiple kernel sizes
   - Handles normal, benign, and malignant classifications
   - Batch normalization and dropout for regularization

3. **Training Pipeline** (`train_model.py`)
   - Dataset loading and preparation
   - Model training with Adam optimizer
   - Performance evaluation (accuracy, precision, recall, F1)

4. **Inference Engine** (`inference.py`)
   - Single image prediction
   - Batch processing
   - Result persistence and statistics

5. **Configuration** (`config.py`)
   - Centralized settings for all components
   - Directory management
   - Model hyperparameters

6. **Utilities** (`utils.py`)
   - Data splitting and loading
   - Image processing functions
   - Metrics calculation
   - Report generation

## Installation & Setup

### Requirements
- Python 3.8+
- NumPy
- (Optional) TensorFlow/PyTorch for GPU acceleration

### File Structure

\`\`\`
brain-tumor-detection/
├── scripts/
│   ├── main.py              # Main execution script
│   ├── preprocess.py        # Data preprocessing
│   ├── model.py             # MSCNN architecture
│   ├── train_model.py       # Training pipeline
│   ├── inference.py         # Inference engine
│   ├── config.py            # Configuration
│   └── utils.py             # Utility functions
├── data/
│   ├── raw/                 # Raw MRI images
│   ├── train/               # Training data
│   ├── test/                # Test data
│   └── validation/          # Validation data
├── models/
│   └── brain_tumor_mscnn.h5 # Trained model
└── output/
    └── results/             # Inference results
\`\`\`

## Usage

### 1. Preprocessing Pipeline
\`\`\`bash
python scripts/main.py --preprocess
\`\`\`

### 2. Training Pipeline
\`\`\`bash
python scripts/main.py --train
\`\`\`

### 3. Single Image Inference
\`\`\`bash
python scripts/main.py --infer --image path/to/mri_image.nii
\`\`\`

### 4. Batch Processing
\`\`\`bash
python scripts/main.py --infer
\`\`\`

### 5. Complete Pipeline
\`\`\`bash
python scripts/main.py --full
\`\`\`

## Model Details

### Architecture: MSCNN
- **Input**: 256×256×1 (single-channel MRI image)
- **Convolutional Blocks**: 3 blocks with increasing filters (32→64→128)
- **Multi-Scale Branches**: Parallel kernels (1×1, 3×3, 5×5)
- **Output**: 3-class classification (Normal, Benign, Malignant)

### Classification Output
- **Class 0**: Normal (No Tumor)
- **Class 1**: Benign Tumor
- **Class 2**: Malignant Tumor

### Performance Metrics
- Accuracy
- Precision
- Recall
- F1-Score
- Sensitivity
- Specificity

## Preprocessing Steps

1. **Skull Stripping**: Removes non-brain tissue
2. **Normalization**: Zero mean, unit variance
3. **Resizing**: Standardizes to 256×256
4. **Augmentation**: Rotation, flipping, noise injection

## Data Augmentation

- Rotation (±20°)
- Horizontal flip
- Gaussian noise (σ=0.01)

## Inference Results

Results include:
- Tumor classification (0-2)
- Confidence score (0-1)
- Severity assessment
- Per-class probabilities
- Processing timestamp

## Configuration Parameters

### Preprocessing
- Target size: 256×256
- Normalization: Enabled
- Skull stripping: Enabled
- Augmentation: Enabled

### Training
- Epochs: 20
- Batch size: 32
- Learning rate: 0.001
- Optimizer: Adam
- Loss: Categorical Crossentropy

### Model Input
- Shape: (256, 256, 1)
- Classes: 3
- Activation: ReLU + Softmax

## Output Examples

### Single Image Result
\`\`\`
Tumor Detected: True
Classification: Malignant Tumor
Confidence: 0.8734
Severity: High (Malignant)

Confidence Scores:
- Normal (No Tumor): 0.0245
- Benign Tumor: 0.1021
- Malignant Tumor: 0.8734
\`\`\`

### Batch Processing Statistics
\`\`\`
Total Processed: 45
Tumors Detected: 23
Normal Cases: 22
Detection Rate: 51.11%
Average Confidence: 0.8456
\`\`\`

## Performance Considerations

- **GPU**: Use TensorFlow/PyTorch for faster training (10-50x speedup)
- **Batch Size**: Adjust based on available memory
- **Model Size**: ~50-100MB after training
- **Inference Time**: ~100-500ms per image (CPU), ~10-50ms (GPU)

## Error Handling

The system includes error handling for:
- Missing files
- Invalid image formats
- Memory constraints
- Model loading failures

## Future Enhancements

1. 3D CNN support for volumetric analysis
2. Attention mechanisms for focus on tumor regions
3. Ensemble methods combining multiple models
4. Real-time webcam feed processing
5. Integration with DICOM viewers

## Contributing

To extend or modify:
1. Update `config.py` for new parameters
2. Modify `model.py` for architecture changes
3. Extend `utils.py` with new utilities
4. Update `preprocess.py` for new preprocessing methods

## License

This project is available for research and educational purposes.
