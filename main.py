import diagram 
import data
import statistics

prices = data.create_data() 

average, middle = statistics.analyze_prices(prices)

print("Priser", prices)
print("Medelvärde", average)
print("Median", middle)


diagram.show_histogram(prices) 
