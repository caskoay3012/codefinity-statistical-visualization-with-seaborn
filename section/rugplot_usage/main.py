import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Reading the file
df = pd.read_csv('https://codefinity-content-media.s3.eu-west-1.amazonaws.com/66ba0c8e-8422-413c-b7e1-74bd24c61656/tips.csv')

# Set the style and custom colors
sns.set_style('darkgrid', {
    'axes.grid': False,
    'axes.facecolor': 'aliceblue'
})

# 1. Create the main KDE plot
sns.kdeplot(
    x='total_bill',
    hue='sex',
    palette='magma',
    multiple='layer',
    fill=True,
    data=df
)

# 2. Add the Rugplot
sns.rugplot(
    # Set the x
    x='total_bill',
    # Set the hue
    hue='sex',
    # Set the height
    height=0.05,
    # Set the palette
    palette='magma',
    # Set the data
    data=df
)

# Display the plot
plt.show()