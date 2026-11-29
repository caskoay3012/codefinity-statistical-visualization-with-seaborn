import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Reading the file
df = pd.read_csv('https://codefinity-content-media.s3.eu-west-1.amazonaws.com/66ba0c8e-8422-413c-b7e1-74bd24c61656/penguins.csv')

# Create a histplot
sns.histplot(
    # Set the data
    data = df,
    # Set the x-axis
    x = 'bill_length_mm',
    # Set the grouping variable
    hue = 'island',
    # Set the visual element
    element = 'step',
    # Set the statistic type
    stat ='density',
    # Set the bin width
    binwidth =1,
    # Set the color palette
    palette ='flare'
)

# Display the plot
plt.show()