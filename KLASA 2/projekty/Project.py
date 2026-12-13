
import random

class Game:
    def __init__(self):
        self.letters = [
            '2', '3', '4', '5', '6', '7',
            '8', '9', '10', 'J', 'Q', 'K', 'A'
        ]
        self.symbols = ["♥", "♦", "♠", "♣"]
        self.cards = [
            letter + symbol
            for symbol in self.symbols
            for letter in self.letters
        ]
        random.shuffle(self.cards)
        self.players = [[], [], [], []]
        self.table = []
        self.pot = 0
    def DealCards(self):
        for t in range(2):
            for player in self.players:
                player.append(self.cards.pop())
    def DealCommunityCards(self, amount):
        for e in range(amount):
            self.table.append(self.cards.pop())
    def ShowTable(self):
        print("STÓŁ:", self.table)
    def PlaceBet(self, player, amount):
        if player.Bet(amount):
            self.pot += amount
            return True
        return False

class Player:
    def __init__(self, name, chips):
        self.name = name
        self.chips = 200
        self.cards = []
        self.folded = False
    def fold(self):
        self.folded = True
    def IsActive(self):
        return not self.folded
    def Bet(self, amount):
        if amount <= 0 or amount > self.chips:
            return False
        self.chips -= amount
        return True
# Pre-round
poker = Game()
poker.deal_cards()

# FLOP
poker.deal_community_cards(3)
poker.show_table()

# Round 1
# TURN
poker.deal_community_cards(1)
poker.show_table()

# Round 2
# RIVER
poker.deal_community_cards(1)
poker.show_table()

# Round 3