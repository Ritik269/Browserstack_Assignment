import json
from config import OUTPUT_FILE



def save_results(results):

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:


        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        "✅ Results saved"
    )