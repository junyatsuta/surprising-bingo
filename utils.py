import numpy as np
import os

def is_bingo(card):
    if not (isinstance(card, np.ndarray) and card.shape == (5, 5)):
        raise ValueError("card must be a 5x5 numpy array")
    # Check rows and columns
    for i in range(5):
        if np.all(card[i, :] == 0) or np.all(card[:, i] == 0):
            return True
    # Check diagonals
    if np.all(np.diag(card) == 0) or np.all(np.diag(np.fliplr(card)) == 0):
        return True
    return False


def satisfies_surprising_bingo(call_numbers, card):
    card = card.copy()  # Create a copy to avoid modifying the original card
    if not (isinstance(call_numbers, list) and all(isinstance(num, int) for num in call_numbers)):
        raise ValueError("call_numbers must be a list of integers.")
    if not (isinstance(card, np.ndarray) and card.shape == (5, 5)):
        raise ValueError("card must be a 5x5 numpy array.")

    for call_number in call_numbers[:-1]:
        card[card == call_number] = 0
        if is_bingo(card):
            return False

    card[card == call_numbers[-1]] = 0
    if not is_bingo(card):
        return False

    return True


def save_call_numbers(call_numbers, dst_dir):
    if not isinstance(call_numbers, list) or not all(isinstance(num, int) for num in call_numbers):
        raise ValueError("call_numbers must be a list of integers.")
    if not isinstance(dst_dir, str):
        raise ValueError("dst_dir must be a string.")
    

    file_path = f"{dst_dir}/call_numbers.txt"
    with open(file_path, 'w') as f:
        for number in call_numbers:
            f.write(f"{number}\n")
    print(f"Call numbers saved to {file_path}")
    return


def save_bingo_cards(cards, dst_dir):
    if not isinstance(cards, list) or not all(isinstance(card, np.ndarray) and card.shape == (5, 5) for card in cards):
        raise ValueError("cards must be a list of 5x5 numpy arrays.")
    if not isinstance(dst_dir, str):
        raise ValueError("dst_dir must be a string.")

    for idx, card in enumerate(cards):
        file_path = f"{dst_dir}/bingo_card_{idx:04d}.txt"
        with open(file_path, 'w') as f:
            for row in card:
                f.write(' '.join(str(num) for num in row) + '\n')
    print(f"Bingo cards saved to {dst_dir}")
    return


def load_call_numbers(dst_dir):
    if not isinstance(dst_dir, str):
        raise ValueError("dst_dir must be a string.")

    file_path = os.path.join(dst_dir, 'call_numbers.txt')
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No call numbers file found in {dst_dir}")

    with open(file_path, 'r') as f:
        call_numbers = [int(line.strip()) for line in f if line.strip().isdigit()]
    
    return call_numbers


def load_bingo_cards(dst_dir):
    if not isinstance(dst_dir, str):
        raise ValueError("dst_dir must be a string.")

    cards = []
    for filename in sorted(os.listdir(dst_dir)):
        if filename.startswith('bingo_card_') and filename.endswith('.txt'):
            file_path = os.path.join(dst_dir, filename)
            with open(file_path, 'r') as f:
                card = np.array([list(map(int, line.strip().split())) for line in f])
                if card.shape == (5, 5):
                    cards.append(card)
                else:
                    raise ValueError(f"Invalid card format in {filename}")
    return cards