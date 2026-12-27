# AI Chatbot for FAQs

A small FAQ chatbot with a web page, an API and a command line. It needs only Flask, and the matching is about 40 lines of Python.

![The chatbot answering questions](docs/screenshot.png)

## Run it

```bash
pip install -r requirements.txt
python app.py              # http://localhost:5000
python chatbot.py          # or chat in the terminal
```

## Add your own questions

Edit `faqs.json`. Give each answer a few ways to ask for it:

```json
{"questions": ["What are your hours?", "When are you open?"], "answer": "9 am to 5 pm."}
```

## How it works

The bot compares the words in your question with every known question. Rare words such as "name" count more than common ones such as "what" (TF-IDF weights with cosine similarity). Below a score of 0.6 it says it doesn't know, rather than guess.

## API

`POST /chat` with `{"message": "Who made you?"}` returns `{"response": "I was created as a project demo."}`. An empty or invalid message returns 400.

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Limits

It matches words, not meaning. "Who developed you?" gets no answer until you add that wording to `faqs.json`.
