import argparse

parser = argparse.ArgumentParser(description='Generate bingo numbers.')
parser.add_argument('--num-cards', required=True, type=int, help='number of bingo cards to generate')
parser.add_argument('--hit-time', type=int, default=30, help='Number of time when the bingo hit. Must be over 21. 30 ~ 40 is recommended. default: 30')
parser.add_argument('--last-number', type=int, help='Last bingo number. default: random number')
parser.add_argument('--dst-dir', type=str, default='./bingo_cards', help='Destination directory to save the generated bingo cards and the call numbers. Default: ./bingo_cards')
parser.add_argument('--mark-center', action='store_true', help='Mark the center square. default: False')


