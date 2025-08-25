def credit_risk_summary(loan, collateral, EAD, PD, RR):
    # Loss Given Default (amount in dollars)
    LGD_amount = EAD * (1 - RR)
    
    # Loss Given Default (percentage with collateral adjustment)
    LGD_percentage = 1 - collateral / EAD
    
    # Expected Loss
    EL = PD * LGD_amount
    
    # Expected Loss with Collateral
    ELC = EAD * PD * LGD_percentage
    
    return {
        "LGD (dollar amount)": LGD_amount,
        "LGD (as a percentage)": LGD_percentage,
        "Expected Loss": EL,
        "Expected Loss with Collateral": ELC
    }

credit_risk_summary(400000, 190000, 320000, 0.06, 0.5)
