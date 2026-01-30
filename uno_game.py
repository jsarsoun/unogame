import random

# Card colors and values
COLORS = ["Red", "Blue", "Green", "Yellow"]
VALUES = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "Skip", "Reverse", "Draw Two"]


class Card:
    def __init__(self, color, value):
        self.color = color
        self.value = value

    def __str__(self):
        return f"{self.color} {self.value}"


class Deck:
    def __init__(self):
        self.cards = [Card(color, value) for color in COLORS for value in VALUES]
        self.cards *= 2  # Two of each card
        self.cards.extend([Card("Wild", "Wild") for _ in range(4)])
        self.cards.extend([Card("Wild", "Draw Four") for _ in range(4)])
        random.shuffle(self.cards)

    def draw(self, n=1):
        return [self.cards.pop() for _ in range(n)]


class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []

    def play_card(self, card):
        self.hand.remove(card)
        return card

    def can_play(self, top_card):
        return any(
            card.color == top_card.color or card.value == top_card.value or card.color == "Wild" for card in self.hand)


def is_valid_play(card, top_card):
    return card.color == top_card.color or card.value == top_card.value or card.color == "Wild"


def main():
    deck = Deck()
    players = [Player(f"Player {i + 1}") for i in range(4)]
    for player in players:
        player.hand = deck.draw(7)

    discard_pile = deck.draw(1)
    current_player = 0
    direction = 1

    while True:
        player = players[current_player]
        top_card = discard_pile[-1]
        print(f"\n{player.name}'s turn")
        print(f"Top card: {top_card}")
        print("Your hand:")
        for i, card in enumerate(player.hand):
            print(f"{i + 1}. {card}")

        if player.can_play(top_card):
            while True:
                choice = input("Choose a card to play (or 'draw' to draw a card): ")
                if choice.lower() == "draw":
                    player.hand.extend(deck.draw())
                    break
                try:
                    card_index = int(choice) - 1
                    chosen_card = player.hand[card_index]
                    if is_valid_play(chosen_card, top_card):
                        played_card = player.play_card(chosen_card)
                        discard_pile.append(played_card)
                        print(f"{player.name} played {played_card}")

                        if played_card.value == "Skip":
                            current_player = (current_player + direction) % len(players)
                        elif played_card.value == "Reverse":
                            direction *= -1
                        elif played_card.value == "Draw Two":
                            next_player = players[(current_player + direction) % len(players)]
                            next_player.hand.extend(deck.draw(2))
                        elif played_card.color == "Wild":
                            new_color = input("Choose a color (Red/Blue/Green/Yellow): ")
                            played_card.color = new_color
                            if played_card.value == "Draw Four":
                                next_player = players[(current_player + direction) % len(players)]
                                next_player.hand.extend(deck.draw(4))
                        break
                    else:
                        print("Invalid play. Try again.")
                except (ValueError, IndexError):
                    print("Invalid input. Try again.")
        else:
            print("No playable cards. Drawing a card.")
            player.hand.extend(deck.draw())

        if len(player.hand) == 0:
            print(f"{player.name} wins!")
            break

        current_player = (current_player + direction) % len(players)


if __name__ == "__main__":
    main()
