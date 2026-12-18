import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Step 1: Load the CSV file
file = Path(__file__).parent.parent / "Data" / "tangent_result(40x40)(8).csv"
data = pd.read_csv(file)


n = "$10^8$"

# Step 2: Plot the data
plt.plot(data["number of tangent"][1:], data["rate"][1:], marker='o', color='b', markersize=3)

# Step 3: Add labels and title
plt.legend()
plt.xlabel(r'Number of Tangent Lines ($n_{\text{tangent}}$)')
plt.ylabel('Keyrate')
plt.grid(True)
plt.title(f"Keyrate for {n} rounds")

# Step 4: Show the graph
plt.tight_layout()
plt.show()