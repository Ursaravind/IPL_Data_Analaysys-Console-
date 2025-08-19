import matplotlib.pyplot as plt

"""here we are plotting the data that we recieve dynamically through user input"""


def data_plotting(title, x_bar, y_bar, x_label, y_label):
    """here these are the plot functions where we need to send the data to each plot function
    where the data comes dynamically according to the user option
    """
    plt.figure(figsize=(12, 6))
    plt.bar(x_bar, y_bar)
    plt.title(title, fontweight="bold")
    plt.xlabel(x_label, fontsize=14)
    plt.ylabel(y_label, fontsize=14)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()