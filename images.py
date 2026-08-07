import os
import uuid
import requests

from config import IMAGE_DIR



def download_image(driver,article):

    try:

        image = driver.find_element(
            "css selector",
            "article img"
        )


        url=image.get_attribute("src")


        filename=(
            str(uuid.uuid4())
            + ".jpg"
        )


        path=os.path.join(
            IMAGE_DIR,
            filename
        )


        response=requests.get(url)


        with open(path,"wb") as f:
            f.write(response.content)


        return path


    except Exception:

        return ""