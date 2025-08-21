

# Create your views here.
import random
from django.shortcuts import render

# Dummy synonym pool for shadowing
WORD_POOL = {
    "hello": ["hi", "hey", "hola"],
    "world": ["earth", "globe", "planet"],
    "from": ["out", "via", "through"],
    "django": ["flask", "python", "framework"],
    "light": ["dark", "shadow", "bright"]
}

def generate_shadow_sentence(sentence, target_length):
    words = sentence.split()
    shadow_words = []

    for word in words:
        if word.lower() in WORD_POOL:
            shadow_words.append(random.choice(WORD_POOL[word.lower()]))
        else:
            shadow_words.append(word)

    shadow_sentence = " ".join(shadow_words)

    # Adjust to exact character length by trimming/padding
    if len(shadow_sentence) > target_length:
        shadow_sentence = shadow_sentence[:target_length]
    elif len(shadow_sentence) < target_length:
        shadow_sentence += " " * (target_length - len(shadow_sentence))

    return shadow_sentence


def home(request):
    result = None
    if request.method == "POST":
        sentence = request.POST.get("sentence")
        length = int(request.POST.get("length"))
        result = generate_shadow_sentence(sentence, length)

    return render(request, "index.html", {"result": result})
