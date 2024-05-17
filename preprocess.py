from PIL import Image
import os

def crop_images(input_folder, output_folder, crop_size=(224, 224)):
    os.makedirs(output_folder, exist_ok=True)
    
    image_files = [f for f in os.listdir(input_folder) if f.lower().endswith(('png', 'jpg', 'jpeg'))]
    
    for image_file in image_files:
        with Image.open(os.path.join(input_folder, image_file)) as img:
            width, height = img.size
            left = (width - crop_size[0]) / 2
            top = (height - crop_size[1]) / 2
            right = (width + crop_size[0]) / 2
            bottom = (height + crop_size[1]) / 2

            img_cropped = img.crop((left, top, right, bottom))
            
            img_cropped.save(os.path.join(output_folder, image_file))

folders = ['archive/HAM10000_images_part_1', 'archive/HAM10000_images_part_2']
output_folder = 'archive/preprocessed_image'

for folder in folders:
    input_folder = folder
    crop_images(input_folder, output_folder)