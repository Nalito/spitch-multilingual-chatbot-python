# spitch-multilingual-chatbot-python

## Initial Setup 🦾
Clone repo and create a virtual environment
```
$ git clone https://github.com/Nalito/spitch-multilingual-chatbot-python.git
$ cd spitch-multilingual-chatbot-python
$ python3 -m venv venv
$ . venv/bin/activate
```
Install dependencies
```
$ (venv) pip install spitch
```

## Running the Streamlit App 🏗️
```
$ (venv) python chatbot.py
```
You can go ahead to deploy the application to the Streamlit Community Cloud, just be sure to replace the dummy API key with your own API key in line 9 in [app.py](app.py). *PS. You'll get an Authentication error if you don't do so.*
If you don't have a Spitch API key yet, please head over to [spitch.studio](https://spitch.studio) to create a Spitch developer account and access your API key.

## More on Spitch 💫
This project was built using the [Spitch](https://spitch.app) transcription feature. Spitch is a language company focused on developing small language models for African languages, and as at now, they have currently created models for Yoruba, Igbo, Hausa, and English with more languages coming soon.
In addition to the speech transcription feature, [Spitch](https://spitch.app) has also developed three other amazing features;
1. **Machine Translation**: To convert text in one language to text in another language.
2. **Speech Generation (Text-to-Speech)**: To convert text in one language to audio in the same language.
3. **Tone Marking (Diacritics)**: To format text in one language with the proper intonations.

Head over to the [Playground](https://spitch.studio) to try it out, and if you're itching to get started coding with our APIs, we have a reliable [documentation](https://docs.spitch.app) to get started.
