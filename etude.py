import pandas
import  matplotlib.pyplot as plt
import numpy as np


def plot_data(data):
    plt.figure(figsize=(10, 6))
    plt.plot(data['x'], data['y'], marker='o', linestyle='-', color='b')
    plt.title('Data Plot')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True)
    plt.show()
    
def analyze_data(data):
    mean_y = np.mean(data['y'])
    median_y = np.median(data['y'])
    std_y = np.std(data['y'])
    
    print(f"Mean of y: {mean_y}")
    print(f"Median of y: {median_y}")
    print(f"Standard Deviation of y: {std_y}")
    
def main():
    # Sample data creation
    data = {
        'x': np.arange(1, 11),
        'y': np.random.randint(1, 100, 10)
    }
    
    df = pandas.DataFrame(data)
    
    print("Data:")
    print(df)
    
    plot_data(df)
    analyze_data(df)
    
if __name__ == "__main__":
    main()
    