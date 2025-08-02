# This is a script to calculate your maximum paint charges capacity
# after a certain amount of days
# on https://wplace.live/
# assuming you log in once a day and place all of your pixels
# The droplets gained from level-ups will be ignored

# # # CONSTANTS # # #
# Constant for maximum droplets gainable per day
# 1 droplet every 30 seconds
# 2 droplets every 1 minute
# 24 * 60 minutes a day = 1440
# 1440 * 2 = 2880
MAX_DROPLETS_A_DAY: int = 2880

# Constants for cost of new maximum capacity and increase
CAPACITY_INCREASE: int = 5
CAPACITY_INCREASE_COST: int = 500

def calculate_new_max(current_max: int, amount_days: int) -> int:
    amount_droplets: int = 0

    for _ in range(amount_days):

        # Gain droplets
        if current_max <= MAX_DROPLETS_A_DAY:
            amount_droplets += current_max
        elif current_max > MAX_DROPLETS_A_DAY:
            amount_droplets += MAX_DROPLETS_A_DAY

        # Buy upgrades
        while amount_droplets >= CAPACITY_INCREASE_COST:
            current_max += CAPACITY_INCREASE
            amount_droplets -= CAPACITY_INCREASE_COST 

    return current_max

def main() -> None:
    # Get user input
    try:
        print("What is your current maximum paint charges capacity?", end='\t')
        current_max: int = int(input(''))
        if current_max <= 0:
            print("Value must be greater than 0!")
            return

        print("How many days do you want to simulate?", end='\t')
        amount_days: int = int(input(''))
        if amount_days < 0:
            print("Value cannot be negative!")
            return

    except ValueError:
        print("Input must be a number!")
        return

    new_max: int = calculate_new_max(current_max, amount_days)
    print(f"\nAfter {amount_days} days, your new maximum capacity will be: {new_max}")


if __name__ == "__main__":
    main()
