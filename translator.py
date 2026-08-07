from deep_translator import GoogleTranslator



def translate_titles(results):

    translator = GoogleTranslator(
        source="es",
        target="en"
    )


    for article in results:

        article["title_english"] = (
            translator.translate(
                article["title_spanish"]
            )
        )


    return results