from database import save_vocabulary, get_vocabulary

save_vocabulary(
    "Example",
    "Something used to explain an idea.",
    "This is an example sentence."
)

words = get_vocabulary()

print(words)