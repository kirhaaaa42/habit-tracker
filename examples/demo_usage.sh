#!/bin/bash

export PYTHONPATH=src

python main.py --help

python main.py -i data/habits.json -o data/output.json --mode process --min-streak 2

python main.py -i data/habits.json --mode analyze --category здоровье

python main.py -i data/habits.json --mode stats