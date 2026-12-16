"""Run the dialogue interpreter from any directory in this checkout."""
from casaubon.dialogue import main

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from None
