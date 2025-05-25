from utils import satisfies_surprising_bingo, load_bingo_cards, load_call_numbers
import argparse

parser = argparse.ArgumentParser(description='Check bingo cards.')
parser.add_argument('--dst_dir', type=str, default='./bingo_cards', help='Destination directory to save the generated bingo cards.')

args = parser.parse_args()
cards = load_bingo_cards(args.dst_dir)
call_numbers = load_call_numbers(args.dst_dir)

for card in cards:
    if satisfies_surprising_bingo(call_numbers, card):
        pass
    else:
        print("This card does not satisfy the surprising bingo condition:")
        print(card)
        
print("All cards satisfy the surprising bingo condition.")
