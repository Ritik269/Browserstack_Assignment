import os
import uuid


BASE_URL = "https://elpais.com/"
OPINION_URL = "https://elpais.com/opinion/"

OUTPUT_DIR = "output"
IMAGE_DIR = "images"

OUTPUT_FILE = (
    f"{OUTPUT_DIR}/articles_{uuid.uuid4()}.json"
)


BROWSERSTACK = (
    os.getenv("BROWSERSTACK") == "true"
)