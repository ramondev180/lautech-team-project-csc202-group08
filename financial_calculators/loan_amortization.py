"""
Module for generating loan amortization schedules.

This module defines the LoanAmortizationCalculator class, which calculates
the periodic payment for a loan and generates a detailed amortization schedule
showing principal, interest, and remaining balance for each payment period.
It supports different payment frequencies and optional extra payments.
"""

from decimal import Decimal, InvalidOperation, getcontext

# Set precision for Decimal calculations
getcontext().prec = 10

class LoanAmortizationCalculator:
    """
    Calculates loan payments and generates an amortization schedule.
    """

    def _calculate_periodic_payment(self, principal: Decimal, annual_rate: Decimal,
                                    total_periods: int, payment_frequency: int) -> Decimal:
        """
        Calculates the fixed periodic payment for a loan.

        Formula: P = [ L * c * (1 + c)^n ] / [ (1 + c)^n – 1]
        Where:
            P = Periodic Payment
            L = Loan Principal
            c = Periodic interest rate (annual_rate / payment_frequency)
            n = Total number of payments (loan_term_years * payment_frequency)

        Args:
            principal (Decimal): The initial loan principal.
            annual_rate (Decimal): The annual interest rate as a decimal.
            total_periods (int): The total number of payment periods over the loan term.
            payment_frequency (int): The number of payments per year (e.g., 12 for monthly).

        Returns:
            Decimal: The calculated periodic payment.

        Raises:
            ValueError: If inputs are invalid or calculation results in division by zero.
        """
        if principal <= 0:
            raise ValueError("Loan principal must be greater than zero.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if total_periods <= 0:
            raise ValueError("Total number of periods must be greater than zero.")
        if payment_frequency <= 0:
            raise ValueError("Payment frequency must be a positive integer.")

        try:
            # If annual_rate is 0, payment is simply principal / total_periods
            if annual_rate == 0:
                return (principal / total_periods).quantize(Decimal('0.01'))

            # Periodic interest rate
            periodic_rate = annual_rate / payment_frequency

            # Calculate (1 + c)^n
            pow_term = (Decimal(1) + periodic_rate)**total_periods

            # Denominator: (1 + c)^n - 1
            denominator = pow_term - Decimal(1)

            if denominator == 0:
                raise ValueError("Cannot calculate payment: denominator is zero. Check rate and periods.")

            # Payment formula
            payment = (principal * periodic_rate * pow_term) / denominator
            return payment.quantize(Decimal('0.01'))
        except InvalidOperation:
            raise ValueError("Invalid numeric operation during payment calculation. Check input values.")
        except OverflowError:
            raise ValueError("Calculation resulted in a value too large to represent.")


    def generate_amortization_schedule(self, principal: Decimal, annual_rate: Decimal,
                                       loan_term_years: int, payment_frequency: int,
                                       extra_payment: Decimal = Decimal('0')) -> str:
        """
        Generates a detailed loan amortization schedule.

        Args:
            principal (Decimal): The initial loan principal amount.
            annual_rate (Decimal): The annual interest rate as a decimal (e.g., 0.05 for 5%).
            loan_term_years (int): The total term of the loan in years.
            payment_frequency (int): The number of payments per year (e.g., 12 for monthly).
            extra_payment (Decimal, optional): An additional amount paid per period. Defaults to 0.

        Returns:
            str: A formatted string representing the amortization schedule.

        Raises:
            ValueError: If any input is invalid or leads to an impossible scenario.
        """
        if principal <= 0:
            raise ValueError("Loan principal must be greater than zero.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")
        if loan_term_years <= 0:
            raise ValueError("Loan term in years must be a positive integer.")
        if payment_frequency <= 0:
            raise ValueError("Payment frequency must be a positive integer.")
        if extra_payment < 0:
            raise ValueError("Extra payment cannot be negative.")

        total_payments = loan_term_years * payment_frequency
        periodic_rate = annual_rate / payment_frequency
        
        # Calculate the regular periodic payment
        try:
            regular_payment = self._calculate_periodic_payment(principal, annual_rate, total_payments, payment_frequency)
        except ValueError as e:
            raise ValueError(f"Could not calculate regular payment: {e}")

        # Total payment per period including extra payment
        total_periodic_payment = regular_payment + extra_payment
        
        # Ensure total_periodic_payment is sufficient to cover interest, otherwise it's an infinite loan
        if total_periodic_payment <= (principal * periodic_rate).quantize(Decimal('0.01')) and principal > 0:
             raise ValueError("Total periodic payment (including extra payment) is not sufficient to cover the interest. Loan will never be paid off.")


        schedule_lines = []
        schedule_lines.append(f"{'Payment #':<12} {'Payment Date':<15} {'Beginning Balance':<20} {'Payment':<15} {'Interest Paid':<15} {'Principal Paid':<15} {'Ending Balance':<20}")
        schedule_lines.append("-" * 117)

        current_balance = principal
        payment_num = 0
        total_interest_paid = Decimal('0')
        total_principal_paid = Decimal('0')
        
        # For simplicity, payment date is just a placeholder here. In a real app, use datetime module.
        # For this CLI, we'll just increment month/year or use a generic 'Payment Date'.
        # Let's use a generic 'Payment Date' for now.
        
        while current_balance > 0 and payment_num < total_payments * 2: # Add a safety break to prevent infinite loops
            payment_num += 1
            
            # Calculate interest for the current period
            interest_paid = (current_balance * periodic_rate).quantize(Decimal('0.01'))

            # Calculate principal paid in this period
            principal_paid = total_periodic_payment - interest_paid

            # Adjust principal_paid if it exceeds remaining balance
            if principal_paid > current_balance:
                principal_paid = current_balance
                # If principal_paid is adjusted, the total_periodic_payment for this last period also adjusts
                # This ensures we don't overpay.
                total_periodic_payment = interest_paid + principal_paid
            
            # Update remaining balance
            current_balance -= principal_paid
            
            # Ensure balance doesn't go negative due to rounding
            if current_balance < 0:
                current_balance = Decimal('0')

            total_interest_paid += interest_paid
            total_principal_paid += principal_paid

            schedule_lines.append(
                f"{payment_num:<12} {'N/A':<15} {current_balance + principal_paid:<20,.2f} {total_periodic_payment:<15,.2f} {interest_paid:<15,.2f} {principal_paid:<15,.2f} {current_balance:<20,.2f}"
            )
            
            if current_balance <= 0:
                break # Loan is paid off

        schedule_lines.append("-" * 117)
        schedule_lines.append(f"Total Payments Made: ${total_principal_paid + total_interest_paid:,.2f}")
        schedule_lines.append(f"Total Principal Paid: ${total_principal_paid:,.2f}")
        schedule_lines.append(f"Total Interest Paid: ${total_interest_paid:,.2f}")

        return "\n".join(schedule_lines)

