# GENG5551-Akida-Chip

## Getting Started

1. Installing [conda](https://conda.io/projects/conda/en/latest/user-guide/install/index.html)
2. Creating conda environment
    - `conda env create -f environment.yml`
    - `conda config --add channels conda-forge`
3. Activating the environment
    - `conda activate akida`
4. Download the Skin Cancer MNIST: HAM10000 dataset from: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000?resource=download
5. Unzip it and move into root folder of repo

## Dataset Description

The HAM10000 dataset is a collection of dermascopic images of common pigmented skin lesions used for training of neural networks for automated diagnosis. It comprises of 10,015 dermatoscopic images sourced from various populations and captured through diverse modalities. It encompasses a comprehensive spectrum of diagnostic categories critical to the study of pigmented lesions. These categories include Actinic keratoses and intraepithelial carcinoma/Bowen's disease (akiec), basal cell carcinoma (bcc), benign keratosis-like lesions (comprising solar lentigines, seborrheic keratoses, and lichen-planus like keratoses, bkl), dermatofibroma (df), melanoma (mel), melanocytic nevi (nv), and vascular lesions (such as angiomas, angiokeratomas, pyogenic granulomas, and hemorrhage, vasc). This dataset is tailored to aid in the training and development of machine learning models in the field of dermatology.

## Model Training Process

1. Each image is sorted into it's respective class folder according the `HAM10000_metadata.csv` 
2. Using the `ImageDataGenerator` the images are rescaled to fit Akida standards. 
3. Fetch pre-trained akidanet model pre-trained weights on imagenet without top layers
4. Add classification head to base model to perform transfer learning for the HAM10000 dataset. The classification head is composed of a dense layer with 512 units followed by Batch Normalization, ReLU and dropout layer. It is followed by another dense layer with 7 units and a final Softmax Activation.
5. Train Keras model and report Accuracy and Loss 
6. Quantize model 
7. Convert model to akida
8. Report new accuracy and loss on Akida

## Run Model Training

1. Run the jupyter notebook `preprocess_and_model.ipynb`
2. This will produce the saved model files that can be used for experimentation

## Run Prototype

NOTE: You do not need to run the training code before running the prototype. All the saved models from the traing stage are already saved in the root folder of this repo. 

1. Run the jupyter notebook `akida_prototype.ipynb`
2. Re-run the last cell as many times as desired to observe the classification of random images from the test set. 
