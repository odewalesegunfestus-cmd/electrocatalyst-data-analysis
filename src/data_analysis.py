# Import Pandas for data analysis
import pandas as pd

# Import Matplotlib for plotting
import matplotlib.pyplot as plt

# Read catalyst dataset
data = pd.read_csv("data/catalyst_data.csv")

# Display first five rows
print(data.head())

# Display dataset information
print()
print("DATASET INFORMATION")
print(data.info())

# Display summary statistics
print()
print("SUMMARY STATISTICS")
print(data.describe())

# Create figure
plt.figure(figsize=(8,6))

# Plot surface area against overpotential
plt.scatter(
    data["Surface_Area_m2g"],
    data["Overpotential_mV"]
)

# Label x-axis
plt.xlabel("Surface Area (m²/g)")

# Label y-axis
plt.ylabel("Overpotential (mV)")

# Add title
plt.title("Surface Area vs Overpotential")

# Add grid
plt.grid(True)

# Save graph
plt.savefig(
    "figures/surface_area_vs_overpotential.png",
    dpi=300,
    bbox_inches="tight"
)

# Show graph
plt.show()

# Save summary statistics to a CSV file
summary = data.describe()

summary.to_csv(
    "results/summary_statistics.csv"
)

print()
print("Summary statistics saved successfully.")

# Create figure
plt.figure(figsize=(8,6))

# Plot surface area against overpotential
plt.scatter(
    data["Surface_Area_m2g"],
    data["Overpotential_mV"]
)

# Label x-axis
plt.xlabel("Surface Area (m²/g)")

# Label y-axis
plt.ylabel("Overpotential (mV)")

# Add title
plt.title("Surface Area vs Overpotential")

# Add grid
plt.grid(True)

# Save graph
plt.savefig(
    "figures/surface_area_vs_overpotential.png",
    dpi=300,
    bbox_inches="tight"
)

# Show graph
plt.show()