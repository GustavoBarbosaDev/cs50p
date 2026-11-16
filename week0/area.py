def main():
    house = area(50, 20)
    garden = area(50, 50)
    total = house + garden
    print("Total area: " + str(total) + "m²")

def area(length, width):
    print(str(length * width) + "m²")
    return length * width

main()