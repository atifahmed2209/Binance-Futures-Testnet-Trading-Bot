from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from config import API_KEY, API_SECRET
from logger import setup_logger

logger = setup_logger()

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Initialized Binance Futures Testnet Client")

    def place_market_order(self, symbol, side, quantity):
        try:
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Response: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Market Order Error: {e}")
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logger.info(f"Response: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Limit Order Error: {e}")
            return None

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price):
        try:
            logger.info(f"Placing STOP-LIMIT order: {side} {quantity} {symbol} @ {price}, Stop: {stop_price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )
            logger.info(f"Response: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Stop-Limit Order Error: {e}")
            return None


def get_user_input():
    print("\n--- Binance Futures Testnet Trading Bot ---")

    symbol = input("Enter symbol (e.g., BTCUSDT): ").upper()
    side = input("Enter side (BUY/SELL): ").upper()
    order_type = input("Order type (MARKET / LIMIT / STOP): ").upper()
    quantity = float(input("Enter quantity: "))

    price = None
    stop_price = None

    if order_type == "LIMIT":
        price = float(input("Enter limit price: "))

    if order_type == "STOP":
        price = float(input("Enter limit price: "))
        stop_price = float(input("Enter stop price: "))

    return symbol, side, order_type, quantity, price, stop_price


def validate_inputs(symbol, side, order_type, quantity):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


if __name__ == "__main__":
    bot = BasicBot(API_KEY, API_SECRET, testnet=True)

    try:
        symbol, side, order_type, quantity, price, stop_price = get_user_input()
        validate_inputs(symbol, side, order_type, quantity)

        if order_type == "MARKET":
            result = bot.place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            result = bot.place_limit_order(symbol, side, quantity, price)

        elif order_type == "STOP":
            result = bot.place_stop_limit_order(symbol, side, quantity, price, stop_price)

        if result:
            print("\nOrder Placed Successfully!")
            print("Order ID:", result["orderId"])
            print("Status:", result["status"])
            print("Symbol:", result["symbol"])
            print("Type:", result["type"])
            print("Side:", result["side"])
        else:
            print("\nOrder Failed. Check logs for details.")

    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        print("Input Error:", ve)

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        print("Unexpected Error:", e)
