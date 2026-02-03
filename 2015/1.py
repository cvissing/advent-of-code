def main():
    with open('1in', 'r') as file:
        content = file.read()

    floor = 0
    count = 0

    for i in content:
        count += 1
        if i == '(':
            floor += 1
        else:
            floor -= 1
            if floor < 0:
                break

    print(f"Floor: {floor}")
    print(f"Move(s): {count}")


# Entry point: Only runs when the script is executed directly
if __name__ == "__main__":
    main()
