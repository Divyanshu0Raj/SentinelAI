from pathlib import Path
import uuid
from PIL import Image

ORIGINAL_FOLDER = Path("/home/divyanshu-singh/PycharmProjects/PythonProject/data_science_journey/SentinelAI/uploads/original")
PROCESSED_FOLDER = Path("/home/divyanshu-singh/PycharmProjects/PythonProject/data_science_journey/SentinelAI/uploads/processed")

ORIGINAL_FOLDER.mkdir(parents=True, exist_ok=True)
PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)


def generate_unique_filename(filename: str) -> str:
    unique_id = uuid.uuid4().hex

    return f"{unique_id}_{filename}"

def save_original_image(filename: str, image_bytes: bytes) -> Path:

    unique_filename = generate_unique_filename(filename)

    save_path = ORIGINAL_FOLDER / unique_filename

    with open(save_path, "wb") as file:
        file.write(image_bytes)

    return save_path


def load_image(image_path: Path) -> Image.Image:

    image = Image.open(image_path)

    return image

def convert_to_rgb(image: Image.Image) -> Image.Image:

    return image.convert("RGB")

def resize_image(image: Image.Image,size=(1024, 1024)) -> Image.Image:

    return image.resize(size)

def save_processed_image(image: Image.Image,filename: str) -> Path:

    save_path = PROCESSED_FOLDER / filename

    image.save(save_path)

    return save_path

def process_image(filename, image_bytes):

    unique_filename = generate_unique_filename(filename)

    original_path = save_original_image(
        unique_filename,
        image_bytes
    )

    image = load_image(original_path)

    image = convert_to_rgb(image)

    image = resize_image(image)

    processed_path = save_processed_image(
        image,
        unique_filename
    )

    return {
        "original_path": original_path,
        "processed_path": processed_path
    }