"""
Module for investment return and risk analysis.

This module defines the InvestmentAnalyzer class, which provides methods
to calculate Compound Annual Growth Rate (CAGR), total return, and
analyze investment risk using the standard deviation of returns.
"""

from decimal import Decimal, InvalidOperation, getcontext
import math

# Set precision for Decimal calculations
getcontext().prec = 10

class InvestmentAnalyzer:
    """
    Performs various investment return and risk calculations.
    """

    def calculate_cagr(self, start_value: Decimal, end_value: Decimal, years: Decimal) -> Decimal:
        """
        Calculates the Compound Annual Growth Rate (CAGR).

        Formula: CAGR = (End Value / Start Value)^(1 / Number of Years) - 1

        Args:
            start_value (Decimal): The initial value of the investment. Must be non-negative.
            end_value (Decimal): The final value of the investment. Must be non-negative.
            years (Decimal): The number of years the investment was held. Must be positive.

        Returns:
            Decimal: The calculated CAGR as a decimal.

        Raises:
            ValueError: If inputs are invalid (e.g., zero start value, non-positive years).
        """
        if start_value <= 0:
            raise ValueError("Start value must be greater than zero for CAGR calculation.")
        if end_value < 0:
            raise ValueError("End value cannot be negative.")
        if years <= 0:
            raise ValueError("Number of years must be positive for CAGR calculation.")

        try:
            # (End Value / Start Value)
            ratio = end_value / start_value
            # (1 / Number of Years)
            exponent = Decimal(1) / years
            # (End Value / Start Value)^(1 / Number of Years)
            power_term = ratio**exponent
            # CAGR = ... - 1
            cagr = power_term - Decimal(1)
            return cagr.quantize(Decimal('0.0001')) # Quantize to 4 decimal places for percentage
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during CAGR calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def calculate_total_return(self, start_value: Decimal, end_value: Decimal) -> Decimal:
        """
        Calculates the total return on an investment.

        Formula: Total Return = (End Value - Start Value) / Start Value

        Args:
            start_value (Decimal): The initial value of the investment. Must be non-negative.
            end_value (Decimal): The final value of the investment. Must be non-negative.

        Returns:
            Decimal: The calculated total return as a decimal.

        Raises:
            ValueError: If start value is zero.
        """
        if start_value <= 0:
            raise ValueError("Start value must be greater than zero for total return calculation.")
        if end_value < 0:
            raise ValueError("End value cannot be negative.")

        try:
            total_return = (end_value - start_value) / start_value
            return total_return.quantize(Decimal('0.0001')) # Quantize to 4 decimal places for percentage
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during total return calculation. Check input values.")


    def analyze_risk(self, returns: list[Decimal]) -> Decimal:
        """
        Analyzes investment risk by calculating the standard deviation of a list of returns.

        Standard deviation measures the dispersion of a set of data from its mean.
        In finance, it's a common measure of volatility or risk.

        Args:
            returns (list[Decimal]): A list of periodic returns (as decimals, e.g., 0.05 for 5%).
                                     Requires at least two data points.

        Returns:
            Decimal: The calculated standard deviation of returns.

        Raises:
            ValueError: If the list of returns is empty or contains fewer than two elements.
        """
        if not returns or len(returns) < 2:
            raise ValueError("At least two return values are required to calculate standard deviation.")

        try:
            # Convert returns to Decimal if they aren't already (though type hint implies they are)
            decimal_returns = [Decimal(r) for r in returns]

            # Calculate the mean (average) of the returns
            mean = sum(decimal_returns) / Decimal(len(decimal_returns))

            # Calculate the sum of squared differences from the mean
            squared_diffs_sum = sum([(r - mean)**2 for r in decimal_returns])

            # Calculate variance (population standard deviation, or sample if n-1 is used)
            # For sample standard deviation (common in finance for historical data): divide by (n-1)
            # For population standard deviation: divide by n
            # We'll use sample standard deviation (n-1)
            if len(decimal_returns) - 1 == 0:
                raise ValueError("Cannot calculate standard deviation with only one data point.")
            
            variance = squared_diffs_sum / Decimal(len(decimal_returns) - 1)

            # Standard deviation is the square root of the variance
            std_dev = variance.sqrt().quantize(Decimal('0.0001')) # Quantize to 4 decimal places
            return std_dev
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during risk analysis. Check return values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")

