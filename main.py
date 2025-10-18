import matplotlib.pyplot as plt

# Data for plotting
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Plot the data
plt.plot(x, y)

# Add labels and a title
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')
plt.title('My First Matplotlib Plot', fontsize=14, color='blue', fontweight='bold', loc='center', pad=20, fontname='Arial')

# Display the plot
plt.show()
