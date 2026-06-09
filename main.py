import plotLight as pl


def main():
    # Initialize variable for constant loop until desired result is reached
    graph = ""

    while graph == "":
        # Initialize variables for data wanted
        starInput = period = author = ""


        # Ask user for star to look up
        starInput = input("Star for Light Curve: ")
        period = int(input("What period of time would you like to look at: "))
        author = input("From where: ")

        try:
            # Receives light curve from plotLight and displays it
            graph = pl.plotLight(starInput, period, author)

        # Prevents crash with star not being found
        except (ValueError, IndexError):
            print("Try a different star or period, couldn't find that one")

main()
