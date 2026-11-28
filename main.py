import plotLight as pl
import wikiFetcher as wiki


def main():
    # Initialize variable for constant loop until desired result is reached
    graph = ""

    while graph == "":
        # Initialize variables for data wanted
        starInput = period = author = ""

        menuChoice = input("What would you like to access?\n\t1. Light Curve Generator\n\t2. Star Wiki\n\t3. Exit\nChoice: ")

        if menuChoice == "1":

            try:
                 # Ask user for star to look up
                starInput = input("Star for Light Curve (Ex: Kepler-8): ")
                period = int(input("What period of time would you like to look at (Ex: 0 *displayed in Wiki*): "))
                author = input("From where aka author (Ex: Kepler): ")

                # Receives light curve from plotLight and displays it
                graph = pl.plotLight(starInput, period, author)

                # Prevents crash with star not being found
            except (ValueError, IndexError):
                print("Try a different star or period, couldn't find that one")

        elif menuChoice == "2":
            print("Star Wiki is currently under construction, heres a prototype but it will be updated soon to give exact info required for light curve generation afterwards")
            wiki.fetch_wiki_stars()

        elif menuChoice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid input, please try again")

main()
