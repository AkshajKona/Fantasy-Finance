import pandas as pd
import matplotlib.pyplot as plt

# Load sample stock data
data = pd.read_csv("sample_data.csv")
data["Date"] = pd.to_datetime(data["Date"])
data.set_index("Date", inplace=True)

# Simulated portfolio: number of shares for each stock
portfolio = {
    "AAPL": 10,
    "GOOG": 5,
    "TSLA": 8
}

# Calculate portfolio value over time
data["Portfolio Value"] = sum(data[stock] * shares for stock, shares in portfolio.items())

# Plot portfolio value over time
plt.figure(figsize=(10, 5))
plt.plot(data.index, data["Portfolio Value"], label="Portfolio Value", color="blue")
plt.title("Simulated Portfolio Value Over Time")
plt.xlabel("Date")
plt.ylabel("Portfolio Value ($)")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("portfolio_performance.png")
plt.show()