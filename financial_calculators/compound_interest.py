"""
Module for Compound Interest and Present Value calculations.

This module defines the CompoundInterestCalculator class, which provides methods
to calculate future value (FV) and present value (PV) based on compound interest
formulas. It uses Python's Decimal type for precise financial calculations.
"""

from decimal import Decimal, InvalidOperation

class CompoundInterestCalculator:
    """
    Calculates future value and present value based on compound interest.
    """

    def calculate_future_value(self, principal: Decimal, annual_rate: Decimal,
                               compounding_frequency: int, years: Decimal) -> Decimal:
        """
        Calculates the future value of an investment with compound interest.

        Formula: FV = P * (1 + r/n)^(n*t)
        Where:
            FV = Future Value
            P = Principal amount
            r = Annual interest rate (as a decimal)
            n = Number of times interest is compounded per year
            t = Number of years the money is invested or borrowed for

        Args:
            principal (Decimal): The initial principal amount. Must be non-negative.
            annual_rate (Decimal): The annual interest rate as a decimal (e.g., 0.05 for 5%). Must be non-negative.
            compounding_frequency (int): The number of times interest is compounded per year (e.g., 1 for annually, 12 for monthly). Must be a positive integer.
            years (Decimal): The number of years the investment is held. Must be non-negative.

        Returns:
            Decimal: The calculated future value, rounded to two decimal places.

        Raises:
            ValueError: If any input is invalid (e.g., negative principal, zero compounding frequency).
        """
        if principal < 0:
            raise ValueError("Principal amount cannot be negative.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if compounding_frequency <= 0:
            raise ValueError("Compounding frequency must be a positive integer.")
        if years < 0:
            raise ValueError("Number of years cannot be negative.")

        try:
            # Calculate the number of compounding periods (n*t)
            num_periods = compounding_frequency * years
            # Calculate the periodic interest rate (r/n)
            periodic_rate = annual_rate / compounding_frequency

            # FV = P * (1 + r/n)^(n*t)
            future_value = principal * (Decimal(1) + periodic_rate)**num_periods
            return future_value.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def calculate_present_value(self, future_value: Decimal, annual_rate: Decimal,
                                compounding_frequency: int, years: Decimal) -> Decimal:
        """
        Calculates the present value of a future amount with compound interest.

        Formula: PV = FV / (1 + r/n)^(n*t)
        Where:
            PV = Present Value
            FV = Future Value
            r = Annual interest rate (as a decimal)
            n = Number of times interest is compounded per year
            t = Number of years the money is invested or borrowed for

        Args:
            future_value (Decimal): The future value amount. Must be non-negative.
            annual_rate (Decimal): The annual interest rate as a decimal (e.g., 0.05 for 5%). Must be non-negative.
            compounding_frequency (int): The number of times interest is compounded per year. Must be a positive integer.
            years (Decimal): The number of years until the future value is received. Must be non-negative.

        Returns:
            Decimal: The calculated present value, rounded to two decimal places.

        Raises:
            ValueError: If any input is invalid (e.g., negative future value, zero compounding frequency).
        """
        if future_value < 0:
            raise ValueError("Future value cannot be negative.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if compounding_frequency <= 0:
            raise ValueError("Compounding frequency must be a positive integer.")
        if years < 0:
            raise ValueError("Number of years cannot be negative.")

        try:
            # Calculate the number of compounding periods (n*t)
            num_periods = compounding_frequency * years
            # Calculate the periodic interest rate (r/n)
            periodic_rate = annual_rate / compounding_frequency

            # Denominator: (1 + r/n)^(n*t)
            denominator = (Decimal(1) + periodic_rate)**num_periods
            if denominator == 0:
                raise ValueError("Cannot calculate present value with a zero denominator. Check rate and years.")

            # PV = FV / (1 + r/n)^(n*t)
            present_value = future_value / denominator
            return present_value.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")

