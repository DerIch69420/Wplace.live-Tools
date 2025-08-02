# This is a script to calculate the days needed
# to reach a certain maximum droplet capacity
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

def calculate_days_needed(current_max: int, desired_max: int) -> int:
    amount_droplets: int = 0
    days_needed: int = 0

    while current_max < desired_max:

        # Update days needed
        days_needed += 1

        # Gain droplets
        if current_max <= MAX_DROPLETS_A_DAY:
            amount_droplets += current_max
        elif current_max > MAX_DROPLETS_A_DAY:
            amount_droplets += MAX_DROPLETS_A_DAY

        # Buy upgrades
        while amount_droplets >= CAPACITY_INCREASE_COST:
            current_max += CAPACITY_INCREASE
            amount_droplets -= CAPACITY_INCREASE_COST

    return days_needed

def main() -> None:
    # Get user input
    try:
        print("What is your current maximum paint charges capacity?", end='\t')
        current_max: int = int(input(''))
        if current_max <= 0:
            print("Value must be greater than 0!")
            return

        print("What is your desired maximum paint charges capacity to be?", end='\t')
        desired_max: int = int(input(''))
        if desired_max < current_max:
            print("Value must be higher than your current maximum capacity!")
            return

    except ValueError:
        print("Input must be a number!")
        return

    days_needed: int = calculate_days_needed(current_max, desired_max)
    print(f"\nYour new maximum capacity will be {desired_max} after {days_needed} days.")


if __name__ == "__main__":
    main()
