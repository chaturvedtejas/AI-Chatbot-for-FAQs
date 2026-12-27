import pytest

from app import app
from chatbot import UNKNOWN, load_bot

NAME = "I am an AI FAQ Chatbot."
HELP = "I can answer frequently asked questions."
MAKER = "I was created as a project demo."


@pytest.mark.parametrize("question,answer", [
    ("what is your name?", NAME), ("What's your name", NAME), ("tell me your name please", NAME),
    ("who made you", MAKER), ("WHAT CAN YOU DO", HELP), ("how are you?", "I'm just code, but I'm here to help!"),
    ("", UNKNOWN), ("a", UNKNOWN), ("???", UNKNOWN), ("how do I exit the building?", UNKNOWN),
    ("what is the capital of France?", UNKNOWN), ("what is your refund policy?", UNKNOWN),
    ("who are the founders?", UNKNOWN), ("how old are you?", UNKNOWN), ("what is your email?", UNKNOWN),
    ("Who built this chatbot?", MAKER), ("what is my name?", UNKNOWN),
])
def test_answers(question, answer):
    assert load_bot().answer(question) == answer


def test_api():
    client = app.test_client()
    assert client.post("/chat", json={"message": "who created you?"}).get_json() == {"response": MAKER}
    assert client.get("/").status_code == 200
    for body in (None, [], {}, {"message": 5}, {"message": "  "}):
        assert client.post("/chat", json=body).status_code == 400


def test_source_files_are_not_served():
    client = app.test_client()
    assert client.get("/app.py").status_code == 404
    assert client.get("/faqs.json").status_code == 404
