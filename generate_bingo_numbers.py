import numpy as np
from option import parser
from utils import satisfies_surprising_bingo, save_call_numbers, save_bingo_cards
from tqdm import tqdm
import os
import shutil

"""
patterns:
0     1     2     3     4     5     6     7
ooooo xxxxx xxxxx xxxxx xxxxx oxxxx xxxxo oxxxx
xxxxx ooooo xxxxx xxxxx xxxxx xoxxx xxxox oxxxx
xxxxx xxxxx ooooo xxxxx xxxxx xxoxx xxoxx oxxxx
xxxxx xxxxx xxxxx ooooo xxxxx xxxox xoxxx oxxxx
xxxxx xxxxx xxxxx xxxxx ooooo xxxxo oxxxx oxxxx
"""

# Generate called numbers except the last for bingo.
def generate_call_numbers(hit_time, last_number, mark_center):
    call_numbers = []
    
    # Distribute numbers evenly across each column
    num_each_col = [0] * 5
    tmp_col_indices = []
    if mark_center:
        tmp_col_indices = np.random.permutation([0, 1, 3, 4]).tolist()
        tmp_col_indices.append(2)
    else:
        tmp_col_indices = np.random.permutation([0, 1, 2, 3, 4]).tolist()
    for i, col_idx in enumerate(tmp_col_indices):
        num_each_col[col_idx] = (hit_time - 1) // 5 + (1 if i < (hit_time - 1) % 5 else 0)

    for col_idx in range(5):
        start = col_idx * 15 + 1
        end = (col_idx + 1) * 15 + 1
        numbers = np.arange(start, end)
        if last_number in numbers:
            numbers = numbers[numbers != last_number]
        selected = np.random.choice(numbers, num_each_col[col_idx], replace=False)
        call_numbers.extend(selected.tolist())
    
    np.random.shuffle(call_numbers)
    return call_numbers


def generate_cards(num_cards, last_number, mark_center, call_numbers):
    cards = []
    last_number_col = (last_number - 1) // 15
    
    print("Generating bingo cards...")
    for _ in tqdm(range(num_cards)):
        card = np.zeros((5, 5), dtype=int) - 1
        if mark_center:
            card[2, 2] = 0
        pattern = np.random.randint(0, 8)
        
        if mark_center and pattern in [2,5,6] and last_number_col == 2:
            pattern = np.random.choice([0,1,3,4,7])

        
        if pattern < 5:
            target_row = pattern
            for col_idx in range(5):
                if col_idx == last_number_col:
                    card[target_row, col_idx] = last_number
                    continue
                candidate_numbers = [number for number in call_numbers if (number - 1) // 15 == col_idx]
                if not candidate_numbers:
                    raise ValueError(f"No available numbers for column {col_idx + 1}.")
                card[target_row, col_idx] = np.random.choice(candidate_numbers)
        
        elif pattern in [5,6]:
            for col_idx in range(5):
                if mark_center and col_idx == 2:
                    continue
                row_idx = col_idx if pattern == 5 else 4 - col_idx
                if col_idx == last_number_col:
                    card[row_idx, col_idx] = last_number
                    continue
                candidate_numbers = [number for number in call_numbers if (number - 1) // 15 == col_idx]
                if not candidate_numbers:
                    raise ValueError(f"No available numbers for column {col_idx + 1}.")
                selected = np.random.choice(candidate_numbers)
                card[row_idx, col_idx] = selected
                
        elif pattern == 7:
            is_center_col = mark_center and last_number_col == 2
            candidate_numbers = [number for number in call_numbers if (number - 1) // 15 == last_number_col]
            if len(candidate_numbers) < 4 or (is_center_col and len(candidate_numbers) < 3):
                raise ValueError("Not enough available numbers for the last number column.")
            selected = np.random.choice(candidate_numbers, 3 if is_center_col else 4, replace=False)
            selected = np.append(selected, last_number)
            selected = np.random.permutation(selected)
            if is_center_col:
                selected = np.insert(selected, 2, 0)  # Mark center square
            card[:, last_number_col] = np.array(selected)
        else:
            raise ValueError("Invalid pattern value.")
        
        tmp_card = card.copy()  # Create a temporary copy of the card
        while True:
            card = tmp_card.copy()  # Create a copy to avoid modifying the original card
            for col_idx in range(5):
                start = col_idx * 15 + 1
                end = (col_idx + 1) * 15 + 1
                numbers = np.arange(start, end)
                for row_idx in range(5):
                    if card[row_idx, col_idx] == -1:
                        while True: 
                            number = np.random.choice(numbers)
                            if number not in card:
                                card[row_idx, col_idx] = number
                                break
            if satisfies_surprising_bingo(call_numbers + [last_number], card):
                break

        cards.append(card)
    
    return cards


def main():
    args = parser.parse_args()
    num_cards = args.num_cards
    hit_time = args.hit_time
    mark_center = args.mark_center
    dst_dir = args.dst_dir
    
    if hit_time < 21:
        raise ValueError("hit_time must be at least 21.")
    if num_cards < 1 or num_cards > 10000:
        raise ValueError("num_cards must be between 1 and 10000.")

    if args.last_number is not None:
        last_number = args.last_number
        if last_number < 1 or last_number > 75:
            raise ValueError("last_number must be between 1 and 75.")
    else:
        last_number = np.random.randint(1, 76)

    # Generate call numbers
    call_numbers = generate_call_numbers(hit_time, last_number, mark_center)
    cards = generate_cards(num_cards, last_number, mark_center, call_numbers)
    
    # Save the generated call numbers and bingo cards
    if os.path.exists(dst_dir):
        # Remove the existing directory and its contents
        shutil.rmtree(dst_dir)
    os.makedirs(dst_dir)
    save_call_numbers(call_numbers + [last_number], dst_dir)
    save_bingo_cards(cards, dst_dir)

if __name__ == "__main__":
    main()