speed_of_light = 300000000

#function to calculate energy from mass using Einstein's equation
def calculate_energy(mass):
    energy=mass*speed_of_light**2
    return int(energy)

def main():
    mass = int(input("Enter mass in kilograms: "))

    energy = calculate_energy(mass)

    print(f"The equivilent energy for given mass is: {energy}")

if __name__ == "__main__":
    main()
