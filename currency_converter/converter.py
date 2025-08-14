"""
Module for currency conversion.

This module defines the CurrencyConverter class, which handles currency conversions
using a set of predefined (or loaded) exchange rates.
"""

from decimal import Decimal, InvalidOperation, getcontext
import json
import os

# Set precision for Decimal calculations
getcontext().prec = 10

class CurrencyConverter:
    """
    Handles currency conversion based on exchange rates.
    """
    def __init__(self):
        """
        Initializes the CurrencyConverter by loading exchange rates.
        """
        self.exchange_rates = self._load_exchange_rates()

    def _load_exchange_rates(self) -> dict:
        """
        Loads exchange rates from a JSON file.
        In a real-world scenario, this would fetch live rates from an API.
        For this project, we'll use a static JSON file for simplicity.

        Returns:
            dict: A dictionary of exchange rates.
        """
        # Determine the path to the data directory
        current_dir = os.path.dirname(__file__)
        # Go up one level to the project root, then into 'data'
        data_dir = os.path.join(current_dir, '..', 'data')
        exchange_rates_file = os.path.join(data_dir, 'historical_exchange_rates.json')

        try:
            with open(exchange_rates_file, 'r') as f:
                rates = json.load(f)
                # Convert all rate values to Decimal for precision
                for base, conversions in rates.items():
                    for target, rate in conversions.items():
                        rates[base][target] = Decimal(str(rate))
                return rates
        except FileNotFoundError:
            print(f"Warning: Exchange rates file not found at {exchange_rates_file}. Using empty rates.")
            return {}
        except json.JSONDecodeError:
            print(f"Warning: Error decoding JSON from {exchange_rates_file}. Using empty rates.")
            return {}
        except Exception as e:
            print(f"An unexpected error occurred loading exchange rates: {e}. Using empty rates.")
            return {}

    def convert(self, amount: Decimal, from_currency: str, to_currency: str) -> Decimal:
        """
        Converts an amount from one currency to another.

        Args:
            amount (Decimal): The amount to convert. Must be non-negative.
            from_currency (str): The three-letter ISO code of the source currency (e.g., 'USD').
            to_currency (str): The three-letter ISO code of the target currency (e.g., 'EUR').

        Returns:
            Decimal: The converted amount, rounded to two decimal places.

        Raises:
            ValueError: If currencies are not supported, amount is negative, or exchange rate is missing.
        """
        if amount < 0:
            raise ValueError("Amount to convert cannot be negative.")
        if not self.exchange_rates:
            raise ValueError("Exchange rates are not loaded. Cannot perform conversion.")

        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        if from_currency == to_currency:
            return amount.quantize(Decimal('0.01'))

        # Check if direct conversion rate exists
        if from_currency in self.exchange_rates and to_currency in self.exchange_rates[from_currency]:
            rate = self.exchange_rates[from_currency][to_currency]
            if rate <= 0:
                raise ValueError(f"Invalid exchange rate found for {from_currency} to {to_currency}: {rate}")
            return (amount * rate).quantize(Decimal('0.01'))

        # Try indirect conversion via a common base (e.g., USD)
        # This assumes all rates are relative to a common base within the JSON structure,
        # or that we can find a path. For simplicity, we assume rates are directly available
        # or we can go via USD if USD is present as a base.
        
        # A more robust approach would build a graph of currencies and find shortest path.
        # For this exercise, we'll keep it simple: direct or via USD.
        
        # If from_currency is not a base, but to_currency is, and we have a path from to_currency to from_currency
        # or if we need to go via a common currency (e.g., USD)
        
        # Let's assume for simplicity, all rates are against USD, or directly available.
        # If not direct, try converting to USD first, then from USD to target.
        
        # If from_currency is not a base, check if it's a target of any base
        # This implies we can calculate the inverse rate.
        
        # Let's simplify: if direct rate not found, check inverse.
        if to_currency in self.exchange_rates and from_currency in self.exchange_rates[to_currency]:
            inverse_rate = self.exchange_rates[to_currency][from_currency]
            if inverse_rate <= 0:
                raise ValueError(f"Invalid inverse exchange rate found for {to_currency} to {from_currency}: {inverse_rate}")
            # Amount * (1 / inverse_rate)
            return (amount / inverse_rate).quantize(Decimal('0.01'))

        # Fallback: if USD is a common base in the rates, try converting via USD
        if 'USD' in self.exchange_rates:
            try:
                # Convert from_currency to USD
                amount_in_usd = self.convert(amount, from_currency, 'USD')
                # Convert USD to to_currency
                converted_amount = self.convert(amount_in_usd, 'USD', to_currency)
                return converted_amount.quantize(Decimal('0.01'))
            except ValueError:
                # If conversion via USD fails, then the currencies are truly unsupported or paths are missing
                pass # Let the final ValueError handle it

        raise ValueError(f"Exchange rate not found for {from_currency} to {to_currency}.")

