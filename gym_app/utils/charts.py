import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def create_bar_chart(parent, x_data, y_data, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
    fig.patch.set_facecolor('#1A1A1A') # Match dark theme
    ax.set_facecolor('#1A1A1A')
    
    bars = ax.bar(x_data, y_data, color='#E50914')
    
    ax.set_title(title, color='white')
    ax.set_xlabel(xlabel, color='white')
    ax.set_ylabel(ylabel, color='white')
    
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    
    # Spines
    for spine in ax.spines.values():
        spine.set_color('#686868')

    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    return canvas.get_tk_widget()
