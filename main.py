# recorded_weights
recorded_weights: list[float] = []

# Display the main menu
def display_main_menu() -> str:
    print("--------------------------------")
    print("1. Record weight")
    print("2. Display the recorded weights")
    print("3. Display the weight calculation result")
    print("4. Exit")
    print("--------------------------------")
    return input("Enter your choice: ")

# Record weight
def record_weight() -> None:
    weight = input("Enter your weight(kg): ")
    # Check if the weight is a number
    try:
        weight = float(weight)
    except ValueError:
        print("Invalid weight")
        return
    recorded_weights.append(weight)

# Display the recorded weights
def display_recorded_weights() -> None:
    print("Recorded weights: ")
    if len(recorded_weights) == 0:
        print("No weights recorded")
        return
    for index, weight in enumerate(recorded_weights):
        print(f"{index + 1}. {weight}")

# Display the weight calculation result
def display_weight_calculation_result() -> None:
    print("Weight calculation result: ")
    if len(recorded_weights) == 0:
        print("No weights recorded")
        return
    # Calculate the average weight, the max weight, and the min weight
    average_weight, max_weight, min_weight = calculate_weight_calculation_result(recorded_weights)
    print(f"Average weight: {average_weight}")
    print(f"Max weight: {max_weight}")
    print(f"Min weight: {min_weight}")

# Calculate the average weight, the max weight, and the min weight
def calculate_weight_calculation_result(weights: list[float]) -> tuple[float, float, float]:
    average_weight = round(sum(weights) / len(weights), 2)
    max_weight = max(weights)
    min_weight = min(weights)
    return average_weight, max_weight, min_weight

# main function
def main() -> None:
    while True:
        choice = display_main_menu()
        if choice == "1":
            record_weight()
        elif choice == "2":
            display_recorded_weights()
        elif choice == "3":
            display_weight_calculation_result()
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
