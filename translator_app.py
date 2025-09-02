from tkinter import *
from googletrans import Translator, LANGUAGES

# Supported Indian languages
indian_languages = {
    'Kannada': 'kn',
    'Hindi': 'hi',
    'Marathi': 'mr',
    'Gujarati': 'gu',
    'Tamil': 'ta',
    'Telugu': 'te',
    'English': 'en'
}

def translate_text():
    translator = Translator()
    src_lang = indian_languages[source_lang.get()]
    dest_lang = indian_languages[target_lang.get()]
    translated = translator.translate(text_to_translate.get("1.0", END), src=src_lang, dest=dest_lang)
    translated_text.delete("1.0", END)
    translated_text.insert(END, translated.text)

# GUI Window
root = Tk()
root.title("Multilingual Translator")
root.geometry("500x400")

Label(root, text="Translator App", font=("Helvetica", 16, "bold")).pack(pady=10)

# Language selection
frame = Frame(root)
frame.pack()

Label(frame, text="From:", font=("Helvetica", 12)).grid(row=0, column=0)
source_lang = StringVar(value='English')
OptionMenu(frame, source_lang, *indian_languages.keys()).grid(row=0, column=1)

Label(frame, text="To:", font=("Helvetica", 12)).grid(row=0, column=2)
target_lang = StringVar(value='Hindi')
OptionMenu(frame, target_lang, *indian_languages.keys()).grid(row=0, column=3)

# Input Text
Label(root, text="Enter Text:", font=("Helvetica", 12)).pack()
text_to_translate = Text(root, height=5, width=60)
text_to_translate.pack(pady=5)

# Translate Button
Button(root, text="Translate", command=translate_text, bg="blue", fg="white").pack(pady=10)

# Output Text
Label(root, text="Translated Text:", font=("Helvetica", 12)).pack()
translated_text = Text(root, height=5, width=60)
translated_text.pack(pady=5)

root.mainloop()
