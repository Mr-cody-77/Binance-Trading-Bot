import logging

import questionary
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Initialize logging
import bot.logging_config

from bot.validators import validate_order
from bot.orders import (
    place_market_order,
    place_limit_order
)

console = Console()


def main():

    console.print(
        Panel.fit(
            "[bold cyan]Binance Futures Testnet Trading Bot[/bold cyan]"
        )
    )

    try:

        # Interactive Inputs
        symbol = questionary.select(
            "Select Trading Symbol:",
            choices=[
                "BTCUSDT",
                "ETHUSDT",
                "BNBUSDT",
                "SOLUSDT",
                "XRPUSDT"
            ]
        ).ask()

        symbol = symbol.upper()

        side = questionary.select(
            "Select Order Side:",
            choices=["BUY", "SELL"]
        ).ask()

        order_type = questionary.select(
            "Select Order Type:",
            choices=["MARKET", "LIMIT"]
        ).ask()

        quantity = float(
            questionary.text(
                "Enter Quantity:"
            ).ask()
        )

        price = None

        # LIMIT price input
        if order_type == "LIMIT":

            price = float(
                questionary.text(
                    "Enter Limit Price:"
                ).ask()
            )

        # Validate Input
        validate_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        # Order Summary
        summary_table = Table(title="Order Summary")

        summary_table.add_column("Field", style="cyan")
        summary_table.add_column("Value", style="green")

        summary_table.add_row("Symbol", symbol)
        summary_table.add_row("Side", side)
        summary_table.add_row("Order Type", order_type)
        summary_table.add_row("Quantity", str(quantity))

        if price:
            summary_table.add_row("Price", str(price))

        console.print(summary_table)

        # Confirmation
        confirm = questionary.confirm(
            "Do you want to place this order?"
        ).ask()

        if not confirm:

            console.print(
                "[bold red]Order Cancelled.[/bold red]"
            )

            return

        logging.info(
            f"Received order request | "
            f"Symbol={symbol} | "
            f"Side={side} | "
            f"Type={order_type} | "
            f"Quantity={quantity} | "
            f"Price={price}"
        )

        console.print(
            "\n[bold yellow]Submitting Order...[/bold yellow]\n"
        )

        # MARKET ORDER
        if order_type == "MARKET":

            response = place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        # LIMIT ORDER
        elif order_type == "LIMIT":

            response = place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )

        # Success Table
        result_table = Table(title="Order Response")

        result_table.add_column("Field", style="cyan")
        result_table.add_column("Value", style="green")

        result_table.add_row(
            "Symbol",
            str(response.get("symbol"))
        )

        result_table.add_row(
            "Order ID",
            str(response.get("orderId"))
        )

        result_table.add_row(
            "Status",
            str(response.get("status"))
        )

        result_table.add_row(
            "Executed Qty",
            str(response.get("executedQty"))
        )

        avg_price = response.get("avgPrice")

        if avg_price:
            result_table.add_row(
                "Average Price",
                str(avg_price)
            )

        console.print(
            Panel.fit(
                "[bold green]ORDER SUCCESSFUL[/bold green]"
            )
        )

        console.print(result_table)

    except ValueError as e:

        logging.error(f"Validation Error: {e}")

        console.print(
            f"[bold red]Validation Error:[/bold red] {e}"
        )

    except Exception as e:

        logging.error(f"Application Error: {e}")

        console.print(
            f"[bold red]Application Error:[/bold red] {e}"
        )


if __name__ == "__main__":
    main()