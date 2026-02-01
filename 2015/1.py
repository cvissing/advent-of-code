def main():
    with open('1in', 'r') as file:
        content = file.read()

    floor = 0
    for i in content:
        if i == '(':
            floor += 1
        else:
            floor -= 1

    print(floor)


# Entry point: Only runs when the script is executed directly
if __name__ == "__main__":
    main()
