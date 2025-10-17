from PIL import Image
from pathlib import Path

# Папка с оригинальными изображениями
input_folder = Path("images")
# Папка для обработанных изображений
output_folder = Path("processed_images")
output_folder.mkdir(exist_ok=True)

for img_file in input_folder.iterdir():
    if img_file.suffix.lower() in ['.jpg', '.png']:
        image = Image.open(img_file)
        resized = image.resize((image.width // 2, image.height // 2))
        resized.save(output_folder / img_file.name)

print("Готово! Все изображения обработаны.")
