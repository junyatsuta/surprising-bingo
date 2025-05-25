# Surprising Bingo

ビンゴゲームで最後の番号がコールされた時に、参加者全員が一斉に「ビンゴ！」となるビンゴカードを生成するプログラムです。

This program generates bingo cards so that when the last number is called, all participants get "Bingo!" at the same time.

## Requirements

* Python >= 3.7
* Ubuntu >= 16.04

## Preparation

```bash
$ pip install -r requirements.txt
```

## Card Generation

### Quick generation

```bash
$ python generate_bingo_numbers.py --num-cards=100
```

`--num-cards` argument is the number of cards to be generated. Must be 1 ~ 9999.

A set of 5x5 bingo cards and the called numbers will be generated under `./bingo_cards` directory.

### Options

```bash
$ python generate_bingo_numbers.py \
 --num-cards=100 \
 --hit-time=25 \
 --last-number=41 \
 --dst-dir=path_to_output \
 --mark-center
```

#### arguments explanation
* `--hit-time` : The number of times players get "Bingo". Must be over 21. 30 ~ 40 is recommended. **default: 30**
* `--last-numbers` : Last bingo number. **default: random number**
* `--dst-dir` : Destination directory to save the generated bingo cards and the call numbers. **Default: ./bingo_cards'**
* `--mark-center` : By specifying this option, bingo cards with a pre-marked (free) center space will be generated.
