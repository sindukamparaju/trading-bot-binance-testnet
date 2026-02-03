import argparse
from bot.validators import validate_inputs
from bot.orders import place_market_order, place_limit_order

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\nOrder Request:")
        print(vars(args))

        if args.type == "MARKET":
            result = place_market_order(args.symbol, args.side, args.quantity)
        else:
            result = place_limit_order(args.symbol, args.side, args.quantity, args.price)

        print("\nOrder Successful")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        print("Executed Qty:", result.get("executedQty"))
        print("Average Price:", result.get("avgPrice", "N/A"))

    except Exception as e:
        print("\nOrder Failed:", e)

if __name__ == "__main__":
    main()
