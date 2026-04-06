def suggest_optimization(hour, power):

    if 18 <= hour <= 22:
        return "⚠️ Peak hour detected. Shift usage to night to save cost."
    
    elif power > 3:
        return "⚡ High consumption. Reduce AC or heavy appliances."
    
    else:
        return "✅ Optimal usage."


def calculate_cost(power, hour):

    if 18 <= hour <= 22:
        tariff = 8
    else:
        tariff = 6

    return round(power * tariff, 2)