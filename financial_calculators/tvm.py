"""
Module for Time Value of Money (TVM) calculations.

This module defines the TVMCalculator class, which provides methods
to calculate the future value of an annuity, the present value of an annuity,
and the present value of a perpetuity. It uses Python's Decimal type for precision.
"""

from decimal import Decimal, InvalidOperation, getcontext

# Set precision for Decimal calculations
getcontext().prec = 10

class TVMCalculator:
    """
    Performs various Time Value of Money (TVM) calculations.
    """

    def future_value_annuity(self, payment: Decimal, annual_rate: Decimal, periods: int) -> Decimal:
        """
        Calculates the future value of an ordinary annuity.

        Formula: FV_annuity = Pmt * [((1 + r)^n - 1) / r]
        Where:
            Pmt = Payment per period
            r = Interest rate per period (annual_rate in this case, assuming annual periods)
            n = Number of periods

        Args:
            payment (Decimal): The amount of each periodic payment. Must be non-negative.
            annual_rate (Decimal): The annual interest rate as a decimal (e.g., 0.05 for 5%). Must be non-negative.
            periods (int): The total number of periods. Must be a positive integer.

        Returns:
            Decimal: The calculated future value of the annuity, rounded to two decimal places.

        Raises:
            ValueError: If inputs are invalid (e.g., negative payment, zero periods, negative rate).
        """
        if payment < 0:
            raise ValueError("Payment amount cannot be negative.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if periods <= 0:
            raise ValueError("Number of periods must be a positive integer.")

        try:
            if annual_rate == 0:
                # If rate is 0, FV is simply payment * periods
                return (payment * periods).quantize(Decimal('0.01'))
            
            # (1 + r)^n
            pow_term = (Decimal(1) + annual_rate)**periods
            
            # ((1 + r)^n - 1) / r
            factor = (pow_term - Decimal(1)) / annual_rate
            
            fv_annuity = payment * factor
            return fv_annuity.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during FV of annuity calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def present_value_annuity(self, payment: Decimal, annual_rate: Decimal, periods: int) -> Decimal:
        """
        Calculates the present value of an ordinary annuity.

        Formula: PV_annuity = Pmt * [(1 - (1 + r)^-n) / r]
        Where:
            Pmt = Payment per period
            r = Interest rate per period (annual_rate in this case, assuming annual periods)
            n = Number of periods

        Args:
            payment (Decimal): The amount of each periodic payment. Must be non-negative.
            annual_rate (Decimal): The annual interest rate as a decimal (e.g., 0.05 for 5%). Must be non-negative.
            periods (int): The total number of periods. Must be a positive integer.

        Returns:
            Decimal: The calculated present value of the annuity, rounded to two decimal places.

        Raises:
            ValueError: If inputs are invalid (e.g., negative payment, zero periods, negative rate).
        """
        if payment < 0:
            raise ValueError("Payment amount cannot be negative.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if periods <= 0:
            raise ValueError("Number of periods must be a positive integer.")

        try:
            if annual_rate == 0:
                # If rate is 0, PV is simply payment * periods
                return (payment * periods).quantize(Decimal('0.01'))

            # (1 + r)^-n
            pow_term = (Decimal(1) + annual_rate)**(-periods)
            
            # (1 - (1 + r)^-n) / r
            factor = (Decimal(1) - pow_term) / annual_rate
            
            pv_annuity = payment * factor
            return pv_annuity.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during PV of annuity calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def present_value_perpetuity(self, payment: Decimal, annual_rate: Decimal) -> Decimal:
        """
        Calculates the present value of a perpetuity.

        Formula: PV_perpetuity = Pmt / r
        Where:
            Pmt = Payment per period
            r = Discount rate per period (annual_rate in this case)

        Args:
            payment (Decimal): The amount of each periodic payment. Must be non-negative.
            annual_rate (Decimal): The annual discount rate as a decimal (e.g., 0.05 for 5%). Must be positive.

        Returns:
            Decimal: The calculated present value of the perpetuity, rounded to two decimal places.

        Raises:
            ValueError: If inputs are invalid (e.g., negative payment, zero or negative rate).
        """
        if payment < 0:
            raise ValueError("Payment amount cannot be negative.")
        if annual_rate <= 0:
            raise ValueError("Annual interest rate must be positive for perpetuity calculation.")

        try:
            pv_perpetuity = payment / annual_rate
            return pv_perpetuity.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during PV of perpetuity calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")

