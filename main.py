# SPDX-License-Identifier: MIT
def run(inputs, context):
    budget = inputs['budget']
    fixed_costs = inputs['fixed_costs']
    daily_spending = inputs['daily_spending']
    return {'result': round(budget - fixed_costs - daily_spending, 2)}
