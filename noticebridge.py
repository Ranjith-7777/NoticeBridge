"""Translate student notices paragraph-by-paragraph while preserving exact links."""
import os
import re
import json
import urllib.request

LANGUAGES = {"Tamil": "ta-IN", "Hindi": "hi-IN", "Telugu": "te-IN", "Kannada": "kn-IN", "Malayalam": "ml-IN", "English": "en-IN"}
URL = re.compile(r"https?://[^\s<>]+")

def sections(text, limit=900):
    chunks = []
    for paragraph in re.split(r"\n\s*\n", text.strip()):
        if not paragraph.strip():
            continue
        if len(paragraph) > limit:
            raise ValueError("Split long paragraphs into blocks under 900 characters.")
        chunks.append(paragraph)
    return chunks

def translate(text, target, key, *, opener=urllib.request.urlopen):
    if not key:
        raise ValueError("Configure your Sarvam API key.")
    if target not in LANGUAGES.values():
        raise ValueError("Unsupported target language")
    request = urllib.request.Request("https://api.sarvam.ai/translate",
        data=json.dumps({"input":text,"source_language_code":"auto",
                         "target_language_code":target,"model":"mayura:v1","mode":"formal"}).encode(),
        headers={"api-subscription-key":key,"Content-Type":"application/json"},method="POST")
    with opener(request, timeout=30) as response:
        return json.load(response)["translated_text"]

def translate_notice(text, target, key, translator=translate):
    results = []
    for block in sections(text):
        translated = translator(block, target, key)
        missing = [link for link in URL.findall(block) if link not in translated]
        results.append({"source":block,"translation":translated,"missing_links":missing})
    return results
