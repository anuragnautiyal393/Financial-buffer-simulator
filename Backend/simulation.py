# No imports needed (matplotlib/prints removed for backend)

# Constants (your values)

def run_simulation(starting_balance,monthly_income, daily_expenses,minimum_buffer,simulation_days):
    balance =starting_balance
    lowest_balance = balance
    stressful_days = 0
    daily_balance = []
    
    for day in range(1, int(simulation_days) + 1):
        # Fixed: Monthly income on day 30 (your %30==0), then daily expense
        if day % 30 == 0:  # Matches your code
            balance += monthly_income
        
        balance -= daily_expenses  # Fixed indentation
        
        if balance < lowest_balance:
            lowest_balance = balance
        
        daily_balance.append(balance)
        
        if balance < minimum_buffer:
            stressful_days += 1
    
    # Stress ratio (your logic)
    stress_ratio = stressful_days /simulation_days
    
    # Fixed buffer_gap and verdict (typo: breavh→breach)
    buffer_gap = lowest_balance -minimum_buffer
    
    if stress_ratio < 0.2 and buffer_gap >= 0:
        verdict = "SAFE"
        reason = "Balance remained above buffer with minimal stress"
    elif stress_ratio <= 0.5 and buffer_gap >= -0.5 * minimum_buffer:
        verdict = "RISKY"
        reason = "Moderate stress and manageable buffer violations"
    else:
        verdict = "CRITICAL"
        reason = "Frequent stress or severe buffer breach"
    
    # JSON-ready dict (your 6 returns + extras)
    return {
        'final_balance': round(balance, 2),
        'stressful_days': stressful_days,
        'lowest_balance': round(lowest_balance, 2),
        'stress_ratio_pct': round(stress_ratio * 100, 2),
        'buffer_gap': round(buffer_gap, 2),
        'simulation_days':simulation_days,
        'verdict': verdict,
        'reason': reason,
        'daily_balance': daily_balance  # For frontend Chart.js plot
    }
