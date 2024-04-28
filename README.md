# GENG5551-Akida-Chip

## Getting Started

1. Installing [conda](https://conda.io/projects/conda/en/latest/user-guide/install/index.html)
2. Creating conda environment
    - `conda env create -f environment.yml`
    - `conda config --add channels conda-forge`
3. Activating the environment
    - `conda activate akida`

## Instructions:

1. Download the Skin Cancer MNIST: HAM10000 dataset from: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000?resource=download
2. Unzip it and move into root folder of repo
3. Run `python preprocess.py` to process the images into format sutiable for akida