import random
suits=['heart','diamond','clubs','spade']
ranks=['2','3','4','5','6','7','8','9','10','ace','queen','king','jack']

deck=[f'{rank} of {suit}' for rank in ranks for suit in suits]
random.shuffle(deck)
for card in deck:
    print(card)
