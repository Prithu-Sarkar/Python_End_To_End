"""Small text helper functions."""

print("text_tools is loading, my __name__ is:", __name__)


def clean_name(name):
    return name.strip().title()


if __name__ == "__main__":
    print("Running text_tools directly")
    print(clean_name("  asha kumar "))
