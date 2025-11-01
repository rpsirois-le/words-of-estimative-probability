# Words of Estimative Probability (Python)

A small Python tool that brings Sherman Kent’s 1964 *Words of Estimative Probability* to life. It extracts clauses from text and labels them with classic probability terms like "Probable" or "Almost Certain."

Full credit to Sherman Kent: [https://www.cia.gov/readingroom/docs/CIA-RDP93T01132R000100020036-3.pdf](https://www.cia.gov/readingroom/docs/CIA-RDP93T01132R000100020036-3.pdf).

## Features
- Extracts meaningful clauses using a constituency parser
- Labels clauses according to Kent’s original probability terms
- Filters out fragments and infinitives for clarity
- Lightweight and easy to run locally

## Why Stanza?
[Stanza](https://stanfordnlp.github.io/stanza/) is a Python NLP library from Stanford that uses AI-based models to analyze and parse text, including tokenization, part-of-speech tagging, and constituency parsing.

- We use its **constituency parser** to break sentences into clause-like structures.  
- This allows precise extraction of clauses containing both a noun phrase (subject) and a verb phrase (predicate), filtering out fragments or infinitives like "to succeed."  
- Chosen for its accuracy, simplicity, and ability to handle English text out-of-the-box.

## Requirements
- Python 3.8+
- [stanza](https://stanfordnlp.github.io/stanza/)

## Installation
```bash
pip install stanza
```

## Usage

```bash
python wep.py < input.txt
```

## Input

`input.txt` can contain any plain text. Example:

```text
It is probable that rainfall will exceed the seasonal norm. The market will recover next quarter.
```

JSON describing each clause, its location in the text, and its certainty label:

```json
[
  {
    "clause": "it is probable that rainfall will exceed the seasonal norm",
    "index": 0,
    "length": 58,
    "certainty_label": "Probable",
    "probability": 75,
    "uncertainty": 12
  }
]
```
