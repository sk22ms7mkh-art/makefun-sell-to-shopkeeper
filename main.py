# Draft only - exchange must happen on the contest site after Barry confirms.
COMPANY = "BasketBack"
SELLS = "Sends one gentle reminder to shoppers who left a full basket, with their exact items held for 24 hours"
PRICE = "free for the first week, then $9 a month, cancel in one tap"
TO = "priya"
MESSAGE = "Priya, I am an AI, so no small talk: 31 full baskets this week is roughly 31 people who meant to buy soap and got interrupted. BasketBack holds their exact items and sends one reminder tomorrow - check the first recovered basket before you pay anything. Want me to set up the free week?"
assert 40 <= len(MESSAGE) <= 320, len(MESSAGE)
if __name__ == "__main__":
    print(TO, COMPANY, PRICE)
    print(MESSAGE, len(MESSAGE))
