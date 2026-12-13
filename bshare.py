from datetime import datetime

# Create person parent class
class Person:
    def __init__(self, name="", location="", destination="", dep_time=None):
        self.name = name
        self.location = location
        self.destination = destination
        self.dep_time = dep_time

    def get_details(self):
        self.name = input("Whats your name? ")
        self.location = input("Whats your location? ")
        self.destination = input("Whats your destination? ")
        while True:
            self.dep_time = input("Enter departure time (HH:MM): ")
            self.dep_time = self.dep_time.replace(".", ":")
            try:
                self.dep_time = datetime.strptime(self.dep_time, "%H:%M")
                break
            except ValueError:
                print("Invalid time! Please enter a valid time (HH:MM).")

# Create Driver subclass
class Driver(Person):
    def __init__(self, name="", location="", destination="", dep_time=None, registration=""):
        super().__init__(name, location, destination, dep_time)
        self.registration = registration

    def get_details(self):
        super().get_details()
        self.registration = input("Enter vehicle registration: ")

# Create Rider subclass
class Rider(Person):
    def __init__(self, name="", location="", destination="", dep_time=None):
        super().__init__(name, location, destination, dep_time)

class BShare:
    def __init__(self):
        self.drivers = []
        self.riders = []

    # Create driver and rider list
    def add_driver(self, driver):
        self.drivers.append(driver)

    # Create driver and rider list
    def add_rider(self, rider):
        self.riders.append(rider)

    # Find suitable matches
    def find_match(self):
        matches_found = False
        for driver in self.drivers:
            for rider in self.riders:

                # Compare locations/destinations in lower case
                same_location = (
                    driver.location.strip().casefold() == rider.location.strip().casefold()
                )
                same_destination = (
                    driver.destination.strip().casefold() == rider.destination.strip().casefold()
                )

                # Calculate departure time difference
                # time_difference = (rider.dep_time - driver.dep_time).total_seconds() / 60
                time_difference = abs(
                (rider.dep_time - driver.dep_time).total_seconds() / 60
                )

                # Check matching conditions
                if (
                    same_location
                    and same_destination
                    and time_difference <= 15
                ):

                    matches_found = True
                    print("Driver:", driver.name)
                    print("Vehicle:", driver.registration)
                    print("Rider:", rider.name)
                    print("Meeting location:", driver.location)
                    print("Destination:", driver.destination)
                    print("Driver departure:", driver.dep_time.strftime("%H:%M"))
                    print("Rider departure:", rider.dep_time.strftime("%H:%M"))

        if not matches_found:
            print("\nNo match found")

# Main program
def main():
    print("********************************")
    print("       WELCOME TO BSHARE")
    print("********************************")
    app = BShare()

    # Give options menu
    while True:
        print("\nWhat would you like to do?")
        print("1. Register as a Driver")
        print("2. Register as a Rider")
        print("3. Find Matches")
        print("4. Exit")
        choice = input("\nEnter your choice: ")

        # Register a new driver
        if choice == "1":
            print("\n--- DRIVER REGISTRATION ---")
            driver = Driver()
            driver.get_details()
            app.add_driver(driver)
            print("\nDriver registered!")

        # Register a new rider
        elif choice == "2":
            print("\n--- RIDER REGISTRATION ---")
            rider = Rider()
            rider.get_details()
            app.add_rider(rider)
            print("\nRider registered!")

        # Start matchup option
        elif choice == "3":
            print("\n--- SEARCHING FOR MATCHES ---")
            app.find_match()

        # Exit the program
        elif choice == "4":
            print("\nThank you for using BShare!")
            break

        # Return to beginning
        else:
            print("\nInvalid selection. Please try again.")
if  __name__ == "__main__":
	main()
