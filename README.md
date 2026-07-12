# Dog Breed Image Classifier

An image classification project developed as part of the **Udacity AI Programming with Python Nanodegree**.

The project uses pre-trained Convolutional Neural Networks (CNNs) to classify pet images, determine whether an image contains a dog, identify the dog's breed, and compare the performance of different CNN architectures.

---

# Project Overview

The goal of this project is to evaluate different pre-trained deep learning models for dog image classification.

Instead of training a neural network from scratch, the project uses pre-trained ImageNet models and focuses on building the complete image classification pipeline using Python.

The program:

- Extracts pet labels from image filenames.
- Classifies each image using a pre-trained CNN.
- Determines whether each image contains a dog.
- Calculates classification statistics.
- Compares the performance of multiple CNN architectures.
- Measures the runtime of each model.

---

# Project Objectives

- Correctly identify whether an image contains a dog.
- Correctly identify the breed of dogs whenever possible.
- Compare three different CNN architectures:
  - AlexNet
  - ResNet18
  - VGG16
- Evaluate both classification accuracy and execution time.

---

# CNN Models

The project compares three ImageNet pre-trained models:

| Model | Purpose |
|--------|----------|
| AlexNet | Fast baseline CNN architecture |
| ResNet18 | Deep residual neural network |
| VGG16 | High-accuracy convolutional neural network |

---

# Project Workflow

The program follows the following pipeline:

1. Read command-line arguments.
2. Load pet image filenames.
3. Extract pet labels from filenames.
4. Classify each image using the selected CNN.
5. Compare classifier labels with ground truth labels.
6. Determine whether each label represents a dog.
7. Calculate classification statistics.
8. Print the final performance report.
9. Measure total runtime.

---

# Project Structure

```text
dog-breed-image-classifier/
│
├── src/
│   ├── check_images.py
│   ├── classifier.py
│   ├── classify_images.py
│   ├── get_input_args.py
│   ├── get_pet_labels.py
│   ├── adjust_results4_isadog.py
│   ├── calculates_results_stats.py
│   └── print_results.py
│
├── data/
│   ├── pet_images/
│   ├── uploaded_images/
│   ├── dognames.txt
│   └── imagenet1000_clsid_to_human.txt
│
├── outputs/
│
├── scripts/
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Technologies Used

- Python
- PyTorch
- TorchVision
- Pillow
- argparse

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YourUsername/dog-breed-image-classifier.git
cd dog-breed-image-classifier
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Example:

```bash
python src/check_images.py --dir data/pet_images/ --arch vgg --dogfile data/dognames.txt
```

Available models:

- vgg
- alexnet
- resnet

---

# Example Output

```
Model: VGG

N Images: 40
N Dog Images: 30
N Not-Dog Images: 10

Percentages

pct_match: 87.5
pct_correct_dogs: 100.0
pct_correct_breed: 93.33
pct_correct_notdogs: 100.0

Total Runtime: 0:0:4
```

---

# Results

The project compares the performance of three CNN architectures.

Main evaluation criteria:

- Dog vs Non-Dog classification accuracy
- Dog breed classification accuracy
- Runtime performance

During testing, **VGG16** produced the most consistent overall results while maintaining excellent breed classification accuracy.

---

# Learning Outcomes

Through this project I practiced:

- Python programming
- Dictionaries and complex data structures
- File handling
- Command-line arguments
- Modular programming
- Image preprocessing
- Working with pre-trained CNN models
- Performance evaluation
- Runtime measurement

---

# Acknowledgements

This project was completed as part of the **AI Programming with Python Nanodegree** offered by **Udacity**.

The CNN models (AlexNet, ResNet18, and VGG16) are pre-trained on the ImageNet dataset and are provided by the PyTorch library.

---

# Author

**Nada Mazen Taleeb**
