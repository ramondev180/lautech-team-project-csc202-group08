"""
Financial Alchemist: Comprehensive Financial Analysis Tool

This is the main entry point for the Financial Alchemist CLI application.
It provides a menu-driven interface for users to access various financial tools,
including compound interest, loan amortization, investment analysis, time value of money,
currency conversion, and financial report generation.

-----CSC 202 Project---
Group Leader: Adeyemi Abdulramon Damilare (AKA RamonDev)
Project Title: Financial Alchemist
Group: 8
Date: July 20, 2025
"""

import sys
from decimal import Decimal, getcontext

# Set precision for Decimal calculations to avoid floating-point issues
getcontext().prec = 10

# Import modules from subdirectories
# Ensure these imports are correct based on the directory structure
try:
    from financial_calculators.compound_interest import CompoundInterestCalculator
    from financial_calculators.loan_amortization import LoanAmortizationCalculator
    from financial_calculators.investment_analysis import InvestmentAnalyzer
    from financial_calculators.tvm import TVMCalculator
    from currency_converter.converter import CurrencyConverter
    from reporting.report_generator import ReportGenerator
    from utils.input_validator import get_numeric_input, get_string_input, get_yes_no_input
    from utils.file_handler import save_report_to_file
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Please ensure all Python files are in their correct directories.")
    sys.exit(1)

def display_main_menu():
    """Displays the main menu options to the user with a descriptive introduction."""
    print("\n" + "="*50)
    print("       Financial Alchemist: Main Menu")
    print("="*50)
    print("\nWelcome to Financial Alchemist, your comprehensive command-line financial analysis tool!")
    print("This application helps you make informed financial decisions by providing a suite of calculators and analysis features.")
    print("Explore various aspects of personal finance and investment with ease.")
    print("\nSelect an option below to get started:")
    print("\n1. Compound Interest & Present Value Calculator")
    print("2. Loan Amortization Schedule Generator")
    print("3. Investment Analysis Tool")
    print("4. Time Value of Money (TVM) Calculator")
    print("5. Currency Converter")
    print("6. Generate Comprehensive Financial Report")
    print("7. Exit")
    print("="*50)

def run_compound_interest_tool():
    """Handles the interaction for the Compound Interest & Present Value Calculator."""
    print("\n--- Compound Interest & Present Value Calculator ---")
    calculator = CompoundInterestCalculator()

    while True:
        print("\nSelect an option:")
        print("1. Calculate Future Value (Compound Interest)")
        print("2. Calculate Present Value")
        print("3. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=3)

        if choice == 1:
            principal = get_numeric_input("Enter Principal Amount: ", Decimal, min_val=Decimal('0'))
            annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
            compounding_frequency = get_numeric_input("Enter Compounding Frequency (1=annually, 2=semi-annually, 4=quarterly, 12=monthly, 365=daily): ", int, min_val=1)
            years = get_numeric_input("Enter Number of Years: ", Decimal, min_val=Decimal('0'))
            try:
                future_value = calculator.calculate_future_value(principal, annual_rate, compounding_frequency, years)
                print(f"\nCalculated Future Value: ${future_value:,.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 2:
            future_value = get_numeric_input("Enter Future Value: ", Decimal, min_val=Decimal('0'))
            annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
            compounding_frequency = get_numeric_input("Enter Compounding Frequency (1=annually, 2=semi-annually, 4=quarterly, 12=monthly, 365=daily): ", int, min_val=1)
            years = get_numeric_input("Enter Number of Years: ", Decimal, min_val=Decimal('0'))
            try:
                present_value = calculator.calculate_present_value(future_value, annual_rate, compounding_frequency, years)
                print(f"\nCalculated Present Value: ${present_value:,.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 3:
            break

def run_loan_amortization_tool():
    """Handles the interaction for the Loan Amortization Schedule Generator."""
    print("\n--- Loan Amortization Schedule Generator ---")
    calculator = LoanAmortizationCalculator()

    principal = get_numeric_input("Enter Loan Principal Amount: ", Decimal, min_val=Decimal('0'))
    annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
    loan_term_years = get_numeric_input("Enter Loan Term in Years: ", int, min_val=1)

    while True:
        print("\nSelect Payment Frequency:")
        print("1. Monthly")
        print("2. Quarterly")
        print("3. Annually")
        freq_choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=3)

        if freq_choice == 1:
            payment_frequency = 12
            break
        elif freq_choice == 2:
            payment_frequency = 4
            break
        elif freq_choice == 3:
            payment_frequency = 1
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    extra_payment = get_numeric_input("Enter any optional extra payment per period (0 for none): ", Decimal, min_val=Decimal('0'))

    try:
        schedule_report = calculator.generate_amortization_schedule(
            principal, annual_rate, loan_term_years, payment_frequency, extra_payment
        )
        print("\n" + "="*70)
        print("                 Loan Amortization Schedule")
        print("="*70)
        print(schedule_report)
        print("="*70)

        save_option = get_yes_no_input("Do you want to save this schedule to a file? (yes/no): ")
        if save_option:
            file_name = get_string_input("Enter filename (e.g., loan_schedule.txt): ")
            save_report_to_file(schedule_report, file_name)
            print(f"Schedule saved to {file_name}")

    except ValueError as e:
        print(f"Error: {e}")

def run_investment_analysis_tool():
    """Handles the interaction for the Investment Analysis Tool."""
    print("\n--- Investment Analysis Tool ---")
    analyzer = InvestmentAnalyzer()

    while True:
        print("\nSelect an Investment Analysis Option:")
        print("1. Calculate Compound Annual Growth Rate (CAGR)")
        print("2. Calculate Total Return")
        print("3. Analyze Risk (Standard Deviation of Returns)")
        print("4. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=4)

        if choice == 1:
            start_value = get_numeric_input("Enter Starting Investment Value: ", Decimal, min_val=Decimal('0'))
            end_value = get_numeric_input("Enter Ending Investment Value: ", Decimal, min_val=Decimal('0'))
            years = get_numeric_input("Enter Number of Years: ", Decimal, min_val=Decimal('0'))
            try:
                cagr = analyzer.calculate_cagr(start_value, end_value, years)
                print(f"\nCalculated CAGR: {cagr:.2%}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 2:
            start_value = get_numeric_input("Enter Starting Investment Value: ", Decimal, min_val=Decimal('0'))
            end_value = get_numeric_input("Enter Ending Investment Value: ", Decimal, min_val=Decimal('0'))
            try:
                total_return = analyzer.calculate_total_return(start_value, end_value)
                print(f"\nCalculated Total Return: {total_return:.2%}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 3:
            print("Enter historical returns for each period (e.g., 0.10 for 10%, -0.05 for -5%).")
            print("Enter 'done' when finished.")
            returns = []
            while True:
                ret_str = get_string_input(f"Enter return {len(returns) + 1} (or 'done'): ")
                if ret_str.lower() == 'done':
                    break
                try:
                    ret_val = Decimal(ret_str)
                    returns.append(ret_val)
                except Exception:
                    print("Invalid input. Please enter a number or 'done'.")

            if len(returns) < 2:
                print("Need at least two return values to calculate standard deviation.")
            else:
                try:
                    std_dev = analyzer.analyze_risk(returns)
                    print(f"\nStandard Deviation of Returns (Risk): {std_dev:.4f}")
                except ValueError as e:
                    print(f"Error: {e}")
        elif choice == 4:
            break

def run_tvm_tool():
    """Handles the interaction for the Time Value of Money (TVM) Calculator."""
    print("\n--- Time Value of Money (TVM) Calculator ---")
    calculator = TVMCalculator()

    while True:
        print("\nSelect a TVM Calculation:")
        print("1. Future Value of an Annuity")
        print("2. Present Value of an Annuity")
        print("3. Present Value of a Perpetuity")
        print("4. Back to Main Menu")

        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=4)

        if choice == 1:
            payment = get_numeric_input("Enter Payment Amount per Period: ", Decimal, min_val=Decimal('0'))
            annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
            periods = get_numeric_input("Enter Number of Periods: ", int, min_val=1)
            try:
                fv_annuity = calculator.future_value_annuity(payment, annual_rate, periods)
                print(f"\nFuture Value of Annuity: ${fv_annuity:,.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 2:
            payment = get_numeric_input("Enter Payment Amount per Period: ", Decimal, min_val=Decimal('0'))
            annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
            periods = get_numeric_input("Enter Number of Periods: ", int, min_val=1)
            try:
                pv_annuity = calculator.present_value_annuity(payment, annual_rate, periods)
                print(f"\nPresent Value of Annuity: ${pv_annuity:,.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 3:
            payment = get_numeric_input("Enter Payment Amount per Period: ", Decimal, min_val=Decimal('0'))
            annual_rate = get_numeric_input("Enter Annual Interest Rate (e.g., 5 for 5%): ", Decimal, min_val=Decimal('0')) / Decimal('100')
            try:
                pv_perpetuity = calculator.present_value_perpetuity(payment, annual_rate)
                print(f"\nPresent Value of Perpetuity: ${pv_perpetuity:,.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == 4:
            break

def run_currency_converter_tool():
    """Handles the interaction for the Currency Converter."""
    print("\n--- Currency Converter ---")
    converter = CurrencyConverter()

    # Display available currencies
    print("\nAvailable Currencies (examples): USD, EUR, GBP, JPY, CAD, AUD, CHF, CNY, SEK, NZD")
    print("Note: Exchange rates are simulated/static for this project.")

    from_currency = get_string_input("Enter the currency to convert FROM (e.g., USD): ").upper()
    to_currency = get_string_input("Enter the currency to convert TO (e.g., EUR): ").upper()
    amount = get_numeric_input(f"Enter the amount in {from_currency}: ", Decimal, min_val=Decimal('0'))

    try:
        converted_amount = converter.convert(amount, from_currency, to_currency)
        print(f"\n{amount:,.2f} {from_currency} is equal to {converted_amount:,.2f} {to_currency}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during conversion: {e}")

def run_report_generator_tool():
    """Handles the interaction for the Comprehensive Financial Report Generator."""
    print("\n--- Comprehensive Financial Report Generator ---")
    generator = ReportGenerator()

    report_title = get_string_input("Enter a title for your report: ")
    report_sections = []

    print("\nAdd sections to your report (type 'done' when finished):")
    while True:
        section_title = get_string_input("Enter section title (e.g., 'Loan Analysis', 'Investment Summary') or 'done': ")
        if section_title.lower() == 'done':
            break
        section_content = get_string_input(f"Enter content for '{section_title}' (can be multi-line, press Enter twice to finish): ")
        report_sections.append({"title": section_title, "content": section_content})

    # Basic sensitivity analysis example (can be expanded)
    print("\n--- Sensitivity Analysis (Example) ---")
    print("This section can be used to manually input sensitivity scenarios.")
    print("For a more advanced analysis, integrate with the calculation tools.")
    sensitivity_analysis_notes = get_string_input("Enter notes for sensitivity analysis (e.g., 'What if interest rates increase by 1%?'): ")

    # Recommendations example
    recommendations = get_string_input("Enter your financial recommendations: ")

    try:
        full_report_content = generator.generate_report(
            title=report_title,
            sections=report_sections,
            sensitivity_analysis=sensitivity_analysis_notes,
            recommendations=recommendations
        )
        print("\n" + "="*70)
        print("               Generated Financial Report")
        print("="*70)
        print(full_report_content)
        print("="*70)

        save_option = get_yes_no_input("Do you want to save this report to a file? (yes/no): ")
        if save_option:
            file_name = get_string_input("Enter filename (e.g., financial_report.txt): ")
            save_report_to_file(full_report_content, file_name)
            print(f"Report saved to {file_name}")

    except Exception as e:
        print(f"Error generating report: {e}")


def main():
    """Main function to run the Financial Alchemist application."""
    while True:
        display_main_menu()
        choice = get_numeric_input("Enter your choice: ", int, min_val=1, max_val=7)

        if choice == 1:
            run_compound_interest_tool()
        elif choice == 2:
            run_loan_amortization_tool()
        elif choice == 3:
            run_investment_analysis_tool()
        elif choice == 4:
            run_tvm_tool()
        elif choice == 5:
            run_currency_converter_tool()
        elif choice == 6:
            run_report_generator_tool()
        elif choice == 7:
            print("\nThank you for using Financial Alchemist. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()
