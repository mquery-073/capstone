#A simple page that explains what the app does.
{% extends "base.html" %}
{% block content %}
<h1>About</h1>
<p>This small Flask app helps you decide between two options by flipping a coin.
Heads picks the first option and tails picks the second.</p>
{% endblock %}

# Heads or Tails Decider

## What it does
#The user gives the app two options, and the app chooses between heads or tails at random in order to return an option to the user. This app can be used by someone who is indecisive as to where they want to eat or what color clothing they want to wear.

## How I used AI
Which tool I used, the prompts I gave it “The user enters two options. The program randomly chooses ‘heads’ or ‘tails’ to choose an option for the user to make. When the option is chosen, the program outputs the message stating whether the program chose heads or tails and what option they should pick depending on what the program chose.”

## How to run it
pip install -r requirements.txt
python app.py

#Odd or Even Word Checker

## What it does
The user gives the app a word that must be 14 characters or less. If it is 14 characters or less, the program determines if the word has an odd or even amount of characters. If the word does not meet the requirements, the app returns an error message.

## How I used AI
I gave it the prompt “The user enters a word that is 14 characters or less. If the word is 14 characters or less, the program determines if the word has an odd or even amount of characters”.


## How to run it
pip install -r requirements.txt
python app.py
