#Students have to visualize data using histograms to check the distribution of data.
import matplotlib.pyplot as plt
import numpy as np
# Sample data
data = np.random.normal(loc=0, scale=1, size=1000)
# Create a histogram
plt.hist(data, bins=30, edgecolor='black')
# Add title and labels
plt.title('Histogram of Normally Distributed Data')
plt.xlabel('Value')
plt.ylabel('Frequency')
# Show the plot
plt.show()
