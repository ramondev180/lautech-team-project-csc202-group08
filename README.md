Financial Alchemist: Comprehensive Financial Analysis Tool
Project Overview and Goals

The Financial Alchemist is a command-line interface (CLI) application designed to provide users with a robust set of financial analysis tools. Its primary goal is to simplify complex financial calculations and offer insightful data for informed decision-making. This tool aims to cover a wide range of personal and business financial needs, from basic interest calculations to detailed loan amortization and investment risk analysis.

Key Goals:

    Empower Users: Provide accessible and accurate financial tools without the need for complex software or web interfaces.

    Educational Value: Help users understand the mechanics behind various financial concepts through practical application.

    Comprehensive Analysis: Offer a suite of interconnected tools for a holistic financial perspective.

    Robustness: Ensure accurate calculations, proper error handling, and reliable data persistence.

Requirements Specification

This project adheres to the following requirements:
General Requirements

    Command Line Interface (CLI): All interactions are via the command line. No Graphical User Interface (GUI) or web applications are allowed. Simple console prints are used for output.

    Course Module Understanding: Demonstrates understanding of object-oriented design, file operations, error handling, and modular programming.

    Real-World Problem Solving: Each feature addresses a meaningful financial problem.

    Research Beyond Classroom: Incorporates financial formulas and concepts that may require external research.

    Comprehensive Documentation: Includes this README.md as primary documentation and user manual.

    Robust Input Validation & Error Recovery: User inputs are thoroughly validated, and the application gracefully handles invalid entries, prompting for re-entry.

Technical Requirements

    Python 3.8+: Developed using Python 3.8 or a newer version.

    Standard Library Modules Only: Relies exclusively on Python's standard library (e.g., decimal, math, json, os, sys, unittest). No external third-party libraries are used.

    Object-Oriented Design (OOD): Implements proper class hierarchies with inheritance and polymorphism where appropriate (e.g., base calculator classes).

    File Handling for Data Persistence: Utilizes file I/O for storing and retrieving data (e.g., historical exchange rates, saving reports).

    Comprehensive Error Handling: Uses try-except blocks and custom ValueError exceptions for robust error management.

    Modular, Well-Documented Code: Code is organized into logical modules (.py files), with clear comments and docstrings explaining functionality.

    Standard Library Modules (at least 5):

        decimal: For high-precision financial calculations, avoiding floating-point inaccuracies.

        math: For mathematical operations (e.g., pow, sqrt).

        json: For reading and writing structured data (e.g., exchange rates).

        os: For interacting with the operating system (e.g., path manipulation, directory creation).

        sys: For system-specific parameters and functions (e.g., sys.exit).

        unittest: For creating and running unit tests.

    Unit Tests: Provides unit tests for critical functions to ensure correctness and reliability.

User Guide
Installation

    Clone the Repository:

    git clone <repository_url>
    cd financial_alchemist

    (Note: Replace <repository_url> with the actual URL if this project were in a Git repository.)

    Ensure Python 3.8+: Make sure you have Python 3.8 or a newer version installed. You can check your version with:

    python --version

    or

    python3 --version

    No External Dependencies: This project uses only standard Python libraries, so no pip install commands are necessary.

Running the Application

    Navigate to the Project Root: Open your terminal or command prompt and navigate to the financial_alchemist directory (where main.py is located).

    cd /path/to/financial_alchemist

    Execute the Main Script:

    python main.py

    or

    python3 main.py

Navigating the Application

Upon running main.py, you will be presented with the main menu:

==================================================
       Financial Alchemist: Main Menu
==================================================
1. Compound Interest & Present Value Calculator
2. Loan Amortization Schedule Generator
3. Investment Analysis Tool
4. Time Value of Money (TVM) Calculator
5. Currency Converter
6. Generate Comprehensive Financial Report
7. Exit
==================================================

    Select an Option: Enter the number corresponding to the tool you wish to use and press Enter.

    Input Prompts: Each tool will guide you by prompting for the necessary numerical or text inputs.

    Input Validation: The application includes robust input validation. If you enter invalid data (e.g., text instead of a number, negative values where not allowed), you will be prompted to re-enter the correct input.

    Returning to Main Menu: Most sub-menus or tool sessions will offer an option to return to the main menu.

Key Features and How to Use Them
1. Compound Interest & Present Value Calculator

    Purpose: Calculate the future value of an investment or the present value needed to reach a future sum.

    Inputs: Principal/Future Value, Annual Interest Rate (as a percentage, e.g., 5 for 5%), Compounding Frequency (1=annually, 2=semi-annually, 4=quarterly, 12=monthly, 365=daily), Number of Years.

2. Loan Amortization Schedule Generator

    Purpose: Generate a detailed breakdown of loan payments, showing principal, interest, and remaining balance over time.

    Inputs: Loan Principal, Annual Interest Rate, Loan Term in Years, Payment Frequency (Monthly, Quarterly, Annually), Optional Extra Payment per period.

    Output: A formatted table displaying the schedule and summary totals. You will be prompted to save this schedule to a text file.

3. Investment Analysis Tool

    Purpose: Analyze investment performance and risk.

    Options:

        Calculate Compound Annual Growth Rate (CAGR): Requires Start Value, End Value, and Years.

        Calculate Total Return: Requires Start Value and End Value.

        Analyze Risk (Standard Deviation of Returns): Prompts you to enter historical returns one by one (e.g., 0.10 for 10%, -0.05 for -5%). Type 'done' to finish inputting returns.

4. Time Value of Money (TVM) Calculator

    Purpose: Perform various TVM calculations.

    Options:

        Future Value of an Annuity: Calculates the future value of a series of equal payments. Requires Payment Amount, Annual Interest Rate, and Number of Periods.

        Present Value of an Annuity: Calculates the present value of a series of future equal payments. Requires Payment Amount, Annual Interest Rate, and Number of Periods.

        Present Value of a Perpetuity: Calculates the present value of an infinite series of equal payments. Requires Payment Amount and Annual Interest Rate.

5. Currency Converter

    Purpose: Convert amounts between different currencies.

    Inputs: Amount, From Currency (e.g., USD), To Currency (e.g., EUR).

    Note: Exchange rates are loaded from a static historical_exchange_rates.json file for this project. They are not live rates. The application will list some example supported currencies.

6. Generate Comprehensive Financial Report

    Purpose: Compile various analyses and insights into a structured report.

    Inputs: Report Title, multiple custom sections (title and content), notes for Sensitivity Analysis, and overall Recommendations.

    Output: A formatted text report displayed in the console. You will be prompted to save this report to a text file in the reports/ directory.

7. Exit

    Exits the application.

Technical Documentation
Project Structure

The project is organized into several modules and directories to promote modularity and maintainability:

    lautech-team-project-csc202-group08/
    ├── main.py                             # Main entry point, handles CLI menu and user interaction flow.
    ├── financial_calculators/              # Contains classes for core financial calculations.
    │   ├── __init__.py
    │   ├── compound_interest.py            # Handles Compound Interest (FV) and Present Value (PV) calculations.
    │   ├── loan_amortization.py            # Generates detailed loan amortization schedules.
    │   ├── investment_analysis.py          # Calculates investment returns (CAGR, Total Return) and risk (Std Dev).
    │   └── tvm.py                          # Implements Time Value of Money (TVM) calculations (FV/PV of Annuity, Perpetuity).
    ├── currency_converter/                 # Manages currency conversion functionality.
    │   ├── __init__.py
    │   └── converter.py                    # Performs currency conversions using loaded exchange rates.
    ├── reporting/                          # Handles the generation of financial reports.
    │   ├── __init__.py
    │   └── report_generator.py             # Compiles and formats comprehensive financial reports.
    ├── utils/                              # Utility functions used across the application.
    │   ├── __init__.py
    │   ├── input_validator.py              # Provides robust functions for validating user input.
    │   └── file_handler.py                 # Handles file saving operations, particularly for reports.
    ├── tests/                              # Contains unit tests for verifying core functionalities.
    │   ├── test_compound_interest.py
    │   ├── test_loan_amortization.py
    │   ├── test_investment_analysis.py
    │   ├── test_tvm.py
    │   ├── test_currency_converter.py
    │   └── test_report_generator.py
    ├── data/                               # Stores static data files.
    │   └── historical_exchange_rates.json  # Sample exchange rates data for currency conversion.
    └── README.md                           # This documentation file.

Class Hierarchies and Object-Oriented Design

The application employs an object-oriented approach to encapsulate related functionalities and promote code reusability.

    main.py: Orchestrates the application flow, instantiates calculator/tool objects, and manages user interaction.

    financial_calculators:

        CompoundInterestCalculator: Encapsulates FV and PV logic.

        LoanAmortizationCalculator: Manages loan payment calculation and schedule generation.

        InvestmentAnalyzer: Groups investment return and risk metrics.

        TVMCalculator: Contains various time value of money formulas.

    currency_converter.CurrencyConverter: Handles currency conversion, responsible for loading and using exchange rates.

    reporting.ReportGenerator: Dedicated to assembling and formatting financial reports.

    utils: Contains standalone utility functions that do not require object instantiation for their purpose (e.g., input validation, file saving).

Data Persistence

    Exchange Rates: Historical exchange rates are stored in data/historical_exchange_rates.json. The CurrencyConverter class loads these rates upon initialization.

    Reports: Generated loan amortization schedules and comprehensive financial reports can be saved by the user to .txt files in the reports/ directory using the utils.file_handler.save_report_to_file function.

Error Handling and Input Validation

    utils.input_validator.py: This module is central to robust input handling. It provides functions (get_numeric_input, get_string_input, get_yes_no_input) that:

        Prompt the user for input.

        Validate the input type (e.g., int, Decimal).

        Check against optional min_val and max_val constraints for numeric inputs.

        Handle ValueError (for incorrect type conversion) and InvalidOperation (for Decimal errors).

        Catch EOFError (Ctrl+D) for graceful exit.

        Continuously re-prompt the user until valid input is provided.

    Specific ValueError Exceptions: Within calculation modules, ValueError exceptions are raised for invalid financial inputs (e.g., negative principal, zero interest rate where not allowed, insufficient data for standard deviation). These are caught in main.py and displayed to the user.

Unit Testing

The tests/ directory contains unittest test cases for critical functions in each financial calculation module:

    test_compound_interest.py: Tests calculate_future_value and calculate_present_value.

    test_loan_amortization.py: Tests _calculate_periodic_payment (indirectly) and generate_amortization_schedule.

    test_investment_analysis.py: Tests calculate_cagr, calculate_total_return, and analyze_risk.

    test_tvm.py: Tests future_value_annuity, present_value_annuity, and present_value_perpetuity.

    test_currency_converter.py: Tests convert functionality, including direct, inverse, and via-USD conversions. It uses a mock JSON file for rates.

    test_report_generator.py: Tests generate_report for correct formatting and content inclusion.

To run all tests:

    Navigate to the tests/ directory.

    Run: python -m unittest discover

Precision with Decimal

All financial calculations throughout the application use Python's decimal.Decimal type instead of native float to ensure high precision and avoid floating-point inaccuracies common in financial computations. The global precision is set to 10 decimal places (getcontext().prec = 10).
Future Enhancements

    Live Exchange Rates: Implement fetching real-time exchange rates from an online API.

    Advanced Investment Metrics: Add calculations for Sharpe Ratio, Sortino Ratio, Beta, Alpha, and other portfolio performance metrics.

    Portfolio Management: Allow users to define and track a portfolio of investments, calculate overall portfolio performance, and visualize asset allocation.

    Date-Aware Amortization: Integrate datetime module more deeply to handle specific payment dates and loan start/end dates.

    More Report Customization: Allow users to select specific data points or analyses to include in reports.

    User Profiles/Data Storage: Implement a simple database (e.g., SQLite) or more structured JSON storage to save user inputs and generated reports persistently across sessions.


    Interactive Charts (Text-based): For CLI, consider generating simple ASCII-art charts for visual representation of data (e.g., loan balance over time).
