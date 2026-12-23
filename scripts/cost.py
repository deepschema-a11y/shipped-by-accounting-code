"""cost.py - yearly cost of one app, from your own figures."""
def yearly(sub_month, usage_month, support_hours, hourly, review_hours=2):
    return round(12 * (sub_month + usage_month) + (support_hours + review_hours) * hourly)

if __name__ == "__main__":
    print(yearly(25, 40, 12, 60))
