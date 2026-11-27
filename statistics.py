import numpy as np 
import statistics

def analyze_prices(prices): 
    average = np.mean(prices)
    middle = np.median(prices)
    

    return average, middle 