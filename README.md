Spell Correction and Levenshtein Distance with NLTK
Overview

This Python project demonstrates:

Levenshtein (edit) distance calculation between words in English and Greek.

Automatic spelling correction for English words using NLTK’s word corpus.

Basic spell correction for Greek text using edit distance and a bag-of-words frequency model.

Handling word tokenization, normalization, and case preservation for text correction.

Requirements

Python 3.8+

Libraries:

nltk

re

collections

Install dependencies using pip:

pip install nltk


Additionally, download the NLTK resources:

import nltk
nltk.download('words')

Features
1. Levenshtein Distance Function (LD)

Computes edit distance between two words recursively.

Supports both English and Greek characters.

Example usage:

LD("all", "different")      # Distance between English words
LD("νόμος", "νομός")        # Distance between Greek words

2. English Spell Correction

Uses nltk.corpus.words as the dictionary.

Suggests corrections for misspelled English words.

Example:

incorrect_eng_words = ['teh', 'vdieo']
# Output: Did you mean: the ? Did you mean: video ?

3. Greek Spell Correction

Tokenizes Greek text using regex and normalizes to lowercase.

Counts word frequencies in a sample text (bag-of-words model).

Suggests corrections for Greek words based on edit distance and frequency counts.

Preserves original word casing (uppercase, lowercase, title case).

Example:

correct_text('Καλλά Χριτσουγενα καιι καλή προτοχρονιά?')
# Output: 'Καλά Χριστούγεννα και καλή πρωτοχρονιά?'

Functions

LD(s, t) — Recursive Levenshtein distance

tokens(text) — Tokenizes Greek text

sample(bag, n) — Randomly samples words from bag-of-words

correct(word) — Returns the most likely correction

edits0/edits1/edits2(word) — Generate candidate words with 0, 1, or 2 edits

splits(word) — Returns all possible (first, rest) splits of a word

correct_text(text) — Corrects all words in a text while preserving case

correct_match(match) — Helper for correct_text

case_of(text) — Determines appropriate case transformation function

Notes

The English correction relies on NLTK’s dictionary; Greek uses a custom bag-of-words model.

Supports punctuation and capitalization handling.

Can be extended for larger Greek corpora or other languages.

Author

Georgia Papapanagiotou