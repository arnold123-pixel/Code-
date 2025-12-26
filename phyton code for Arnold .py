def compute_tax_simple(status, income):
    """Simplified tax calculation using bracket thresholds"""
    
    # Bracket thresholds for each status (upper bounds)
    thresholds = {
        0: [8350, 33950, 82250, 171550, 372950],  # Single
        1: [16700, 67900, 137050, 208850, 372950],  # Married Joint
        2: [8350, 33950, 68525, 104425, 186475],  # Married Separate
        3: [11950, 45500, 117450, 190200, 372950]  # Head of Household
    }
    
    # Corresponding tax rates
    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]
    
    if status not in thresholds:
        return "Invalid filing status"
    
    if income <= 0:
        return 0.0
    
    tax = 0.0
    prev_threshold = 0
    
    # Add brackets for current status
    status_thresholds = thresholds[status]
    
    for i in range(len(rates)):
        # Get current threshold (or infinity for last bracket)
        current_threshold = status_thresholds[i] if i < len(status_thresholds) else float('inf')
        
        if income > prev_threshold:
            # Income in this bracket
            bracket_income = min(income, current_threshold) - prev_threshold
            tax += bracket_income * rates[i]
            prev_threshold = current_threshold
        else:
            break
    
    return tax


def main():
    print("Personal Income Tax Calculator for 2009")
    print("Filing status:")
    print("0 - Single filers")
    print("1 - Married filing jointly or qualified widow(er)")
    print("2 - Married filing separately")
    print("3 - Head of household")
    
    try:
        status = int(input("Enter the filing status (0-3): "))
        income = float(input("Enter the taxable income: $"))
        
        if income < 0:
            print("Taxable income cannot be negative.")
            return
        
        tax = compute_tax_simple(status, income)
        
        if isinstance(tax, str):
            print(tax)
        else:
            print(f"Your tax is: ${tax:,.2f}")
            
    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()