import numpy as np
from scipy.optimize import differential_evolution


def simulate_inventory(
    demand,
    initial_inventory,
    order_quantity,
    reorder_point,
    lead_time=7,
    ordering_cost=1000,
    holding_cost=50,
    stockout_cost=200,
    verbose=False
):
    demand = np.asarray(demand, dtype=float)

    # Validation
    if np.any(~np.isfinite(demand)):
        raise ValueError("Demand contains NaN or infinite values.")

    if np.any(demand < 0):
        raise ValueError("Demand cannot contain negative values.")

    if order_quantity <= 0:
        raise ValueError("Order quantity must be > 0.")

    if reorder_point < 0:
        raise ValueError("Reorder point must be >= 0.")

    if initial_inventory < 0:
        raise ValueError("Initial inventory must be >= 0.")

    if lead_time < 0:
        raise ValueError("Lead time must be >= 0.")

    inventory = float(initial_inventory)

    pipeline = []

    total_ordering_cost = 0.0
    total_holding_cost = 0.0
    total_stockout_cost = 0.0
    total_unmet_demand = 0.0

    number_of_orders = 0
    stockout_days = 0

    on_hand_history = []
    order_history = []
    daily_history = []

    for day in range(len(demand)):

        opening_inventory = inventory

        # Receive today's orders
        arrivals_today = sum(
            quantity
            for arrival_day, quantity in pipeline
            if arrival_day == day
        )

        inventory += arrivals_today

        # Remove received orders
        pipeline = [
            (arrival_day, quantity)
            for arrival_day, quantity in pipeline
            if arrival_day > day
        ]

        available_inventory = inventory

        # Demand
        daily_demand = demand[day]

        if inventory >= daily_demand:
            inventory -= daily_demand

        else:
            unmet = daily_demand - inventory

            total_unmet_demand += unmet
            total_stockout_cost += unmet * stockout_cost

            stockout_days += 1
            inventory = 0.0

        # Holding cost
        total_holding_cost += (
            inventory * holding_cost / 365
        )

        # Inventory position
        on_order = sum(
            quantity
            for _, quantity in pipeline
        )

        inventory_position = inventory + on_order

        # Reorder
        order_placed = False

        if inventory_position <= reorder_point:

            arrival_day = day + lead_time

            pipeline.append(
                (arrival_day, order_quantity)
            )

            number_of_orders += 1
            total_ordering_cost += ordering_cost

            order_placed = True

            order_history.append({
                "day": day,
                "quantity": order_quantity,
                "arrival_day": arrival_day
            })

        # History
        on_hand_history.append(inventory)

        daily_history.append({
            "day": day,
            "opening_inventory": opening_inventory,
            "arrivals": arrivals_today,
            "available_inventory": available_inventory,
            "demand": daily_demand,
            "ending_inventory": inventory,
            "on_order": on_order,
            "inventory_position": inventory_position,
            "order_placed": order_placed
        })

        if verbose:
            print(
                f"Day {day}: "
                f"Demand={daily_demand:.2f}, "
                f"Ending={inventory:.2f}, "
                f"IP={inventory_position:.2f}, "
                f"Order={order_placed}"
            )

    # Final metrics
    total_cost = (
        total_ordering_cost
        + total_holding_cost
        + total_stockout_cost
    )

    total_demand = demand.sum()

    fill_rate = (
        1 - total_unmet_demand / total_demand
        if total_demand > 0
        else 1.0
    )

    return {
        "TotalCost": total_cost,
        "OrderingCost": total_ordering_cost,
        "HoldingCost": total_holding_cost,
        "StockoutCost": total_stockout_cost,
        "NumberOfOrders": number_of_orders,
        "UnmetDemand": total_unmet_demand,
        "FillRate": fill_rate,
        "StockoutDays": stockout_days,
        "OnHandHistory": on_hand_history,
        "OrderHistory": order_history,
        "DailyHistory": daily_history
    }


def de_objective(
    x,
    demand,
    initial_inventory,
    lead_time,
    ordering_cost,
    holding_cost,
    stockout_cost,
    target_service_level
):
    """
    Objective function for Differential Evolution.

    x[0] = Order Quantity (Q)
    x[1] = Reorder Point (R)
    """

    order_quantity = int(round(x[0]))
    reorder_point = int(round(x[1]))

    if order_quantity <= 0 or reorder_point < 0:
        return 1e12

    result = simulate_inventory(
        demand=demand,
        initial_inventory=initial_inventory,
        order_quantity=order_quantity,
        reorder_point=reorder_point,
        lead_time=lead_time,
        ordering_cost=ordering_cost,
        holding_cost=holding_cost,
        stockout_cost=stockout_cost
    )

    fill_rate = result["FillRate"]

    if fill_rate < target_service_level:
        penalty = (target_service_level - fill_rate) * 1_000_000
    else:
        penalty = 0

    return result["TotalCost"] + penalty