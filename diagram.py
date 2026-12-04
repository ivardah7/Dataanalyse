import matplotlib.pyplot as plt

def show_histogram(data):
    plt.hist(data, bins=10, edgecolor='Red')
    plt.title("Fördelning av priser")
    plt.xlabel("Pris")
    plt.ylabel("Antal")
    plt.show()
