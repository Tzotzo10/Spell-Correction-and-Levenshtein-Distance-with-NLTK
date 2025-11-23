import nltk
from nltk.metrics.distance  import edit_distance
nltk.download('words')
from nltk.corpus import words
import re
from collections import Counter
import random

#calculating distance between words
def LD(s, t):
    if s == "":
        return len(t)
    if t == "":
        return len(s)
    if s[-1] == t[-1]:
        cost = 0
    else:
        cost = 1
       
    res = min([LD(s[:-1], t)+1,
               LD(s, t[:-1])+1, 
               LD(s[:-1], t[:-1]) + cost])

    return res

#trying some words in English and Greek
eng_word="all"
eng_word2="different"
eng_word3="oof"
eng_word4="foo"
eng_word5="mine"
eng_word6="mine"
eng_word7="gray"
eng_word8="Gray"
gr_word="πάντα"
gr_word2="πάντα"
gr_word3="νόμος"
gr_word4="νομός"
gr_word5="Γεωργία"
gr_word6="γεωργία"
gr_word7="όλα"
gr_word8="διαφορετικά"
print("Distance between \"all\" and \"different\" is:", LD(eng_word, eng_word2))
print("Distance between \"oof\" and \"foo\" is:", LD(eng_word3, eng_word4))
print("Distance between \"mine\" and \"mine\" is:", LD(eng_word5, eng_word6))
print("Distance between \"gray\" and \"Gray\" is:", LD(eng_word7, eng_word8))
print("Distance between \"πάντα\" and \"πάντα\" is:", LD(gr_word, gr_word2))
print("Distance between \"νόμος\" and \"νομός\" is:", LD(gr_word3, gr_word4))
print("Distance between \"Γεωργία\" and \"γεωργία\" is:", LD(gr_word5, gr_word6))
print("Distance between \"όλα\" and \"διαφορετικά\" is:", LD(gr_word7, gr_word8))

#correcting words in English
correct_eng_words = words.words()
incorrect_eng_words=['loose', 'winners', 'teh', 'vdieo']
for word in incorrect_eng_words:
    temp = [(edit_distance(word, w),w) for w in correct_eng_words if w[0]==word[0]]
    print("Did you mean:",sorted(temp, key = lambda val:val[0])[0][1], "?")
    

#correcting words in Greek 
TEXT = "Καλά Χριστούγεννα και καλή πρωτοχρονιά!"
len(TEXT)

#List all the word tokens (consecutive letters) in a text. Normalize to lowercase
def tokens(text):
    return re.findall('[α-ω]+', text.lower()) 

tokens('Hey, I am working with NLTK..!')
WORDS = tokens(TEXT)
len(WORDS)

COUNTS = Counter(WORDS)

#Sample a random n-word sentence from the model described by the bag of words
def sample(bag, n=10):
    return ' '.join(random.choice(bag) for _ in range(n))

#Find the best spelling correction for this word
def correct(word):
    candidates = (known(edits0(word)) or                #Prefer edit distance 0, then 1, then 2; otherwise default to word itself
                  known(edits1(word)) or 
                  known(edits2(word)) or 
                  [word])
    return max(candidates, key=COUNTS.get)

#Return the subset of words that are actually in the dictionary
def known(words):
    return {w for w in words if w in COUNTS}

#Return all strings that are zero edits away from word (i.e., just word itself)
def edits0(word): 
    return {word}

#Return all strings that are two edits away from this word
def edits2(word):
    return {e2 for e1 in edits1(word) for e2 in edits1(e1)}

#Return all strings that are one edit away from this word
def edits1(word):
    pairs      = splits(word)
    deletes    = [a+b[1:]           for (a, b) in pairs if b]
    transposes = [a+b[1]+b[0]+b[2:] for (a, b) in pairs if len(b) > 1]
    replaces   = [a+c+b[1:]         for (a, b) in pairs for c in alphabet if b]
    inserts    = [a+c+b             for (a, b) in pairs for c in alphabet]
    return set(deletes + transposes + replaces + inserts)

#Return a list of all possible (first, rest) pairs that comprise word
def splits(word):
    return [(word[:i], word[i:]) 
            for i in range(len(word)+1)]

alphabet = 'αβγδεζηθικλμνξοπρστυφχψω'

#Correct all the words within a text, returning the corrected text
def correct_text(text):
    return re.sub('[α-ωΑ-Ω]+', correct_match, text)

#Spell-correct word in match, and preserve proper upper/lower/title case
def correct_match(match):
    word = match.group()
    return case_of(word)(correct(word.lower()))

#Return the case-function appropriate for text: upper, lower, title, or just str
def case_of(text):
    return (str.upper if text.isupper() else
            str.lower if text.islower() else
            str.title if text.istitle() else
            str)

print(correct_text('Καλλά Χριτσουγενα καιι καλή προτοχρονιά?'))