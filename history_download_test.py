from data.history_loader import HistoryLoader

loader = HistoryLoader()

data = loader.load_last_200()

print("\n==========================")
print("RESULT")
print("==========================")

print(data)