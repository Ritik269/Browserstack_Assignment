from collections import Counter
import re



def analyze_repeated_words(results):

    words=[]


    for article in results:

        title = article[
            "title_english"
        ].lower()


        title=re.sub(
            "[^a-zA-Z ]",
            "",
            title
        )


        words.extend(
            title.split()
        )


    counter=Counter(words)


    for word,count in counter.items():

        if count>2:

            print(
                word,
                count
            )