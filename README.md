# AI Chatbot for FAQs

A simple rule-based chatbot for answering frequently asked questions (FAQs) via the command line.

## Features
- Rule-based matching for common questions
- Easy to extend with more FAQs
- Command-line interface

## Requirements
- Python 3.7 or higher
- (Optional) scikit-learn, numpy (for ML extension)

## How to Run
1. Clone or download this project.
2. Open a terminal in the project directory.
3. Run the chatbot:

```bash
python chatbot.py
```

4. Type your questions. Type `exit` to quit.

## Customizing FAQs
Edit the `FAQS` dictionary in `chatbot.py` to add or change questions and answers.

## Extending with ML
To add a small ML model for question matching, uncomment the dependencies in `requirements.txt` and extend the code in `chatbot.py`. 