from helpers import clean_name, average


def main():
    names = [clean_name("  asha RAO "), clean_name("ravi kumar")]
    print("Names:", names)
    print("Average score:", average([70, 90]))


if __name__ == "__main__":
    main()
