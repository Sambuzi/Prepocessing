import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import periodogram


if __name__ == "__main__":
    # Legge il file e prende la seconda colonna come serie numerica
    df = pd.read_csv("jewelry.csv")
    series = df.iloc[:, 1].astype(float)

    sampling_frequency = 1.0

    frequencies, power_spectrum = periodogram(series, fs=sampling_frequency)

    plt.figure()
    plt.semilogy(frequencies, power_spectrum)
    plt.ylim([100, 100_000_000])
    plt.xlabel("Frequency")
    plt.ylabel("Magnitude")
    plt.title("Airline passengers periodogram")
    plt.grid(True)

    # La frequenza dominante è quella con potenza massima come abbiamo visto in classe , faccio una stampa su terminale per cosi vedo i dati .
    dominant_frequency = frequencies[np.argmax(power_spectrum)]
    print(f"Dominant freq: {dominant_frequency}, cycles: {1 / dominant_frequency}")
    plt.show()