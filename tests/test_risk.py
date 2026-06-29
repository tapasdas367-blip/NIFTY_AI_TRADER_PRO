from risk.risk_manager import RiskManager

risk = RiskManager()

buy = risk.calculate("BUY",24050)

sell = risk.calculate("SELL",24050)

print()

print("BUY Trade")

print(buy)

print()

print("SELL Trade")

print(sell)