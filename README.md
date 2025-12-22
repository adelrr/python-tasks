# Python Kata Solutions

## 📚 Index

1. [Dictionary Class](#1-dictionary-class)
2. [How Much Will You Spend?](#2-how-much-will-you-spend)
3. [Construct Word from Letters](#3-construct-word-from-letters)
4. [Running Tests](#running-tests)

---

## Project Folder Structure

```text
python-katas/
├── src/
│   ├── dictionary.py
│   ├── shopping.py
│   └── nth_char.py
├── tests/
│   ├── test_dictionary.py
│   ├── test_shopping.py
│   └── test_nth_char.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── README.md
└── requirements.txt
```

---

## Running Tests Locally

```bash
python -m unittest discover -s tests
```

---

## ✅ Notes

* CI runs on every push and pull request
* Tested against Python 3.9–3.11