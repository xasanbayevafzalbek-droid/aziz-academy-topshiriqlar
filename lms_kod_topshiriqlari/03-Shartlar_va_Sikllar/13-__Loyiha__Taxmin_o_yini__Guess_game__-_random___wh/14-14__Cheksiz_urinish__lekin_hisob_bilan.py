secret = 11
attempts = 0

while True:
    guess = int(input())
    attempts += 1
    if guess == secret:
        print(attempts)
        break