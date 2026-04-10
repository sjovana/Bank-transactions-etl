import csv
import random
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path


@dataclass(frozen=True)
class TransactionCategory:
    name: str
    min_amount: float
    max_amount: float


CATEGORIES = [
    TransactionCategory("Groceries", -250.00, -20.00),
    TransactionCategory("Rent", -1200.00, -500.00),
    TransactionCategory("Salary", 1200.00, 2800.00),
    TransactionCategory("Utilities", -300.00, -50.00),
    TransactionCategory("Shopping", -600.00, -30.00),
    TransactionCategory("Entertainment", -200.00, -10.00),
]


def generate_bank_transactions(
    output_file: str = "mock_bank_transactions.csv",
    num_records: int = 1000,
    start_date: str = "2026-01-01",
    num_days: int = 90,
    min_user_id: int = 100,
    max_user_id: int = 150,
    seed: int = 42,
) -> Path:
    random.seed(seed)

    output_path = Path(output_file)
    start_datetime = datetime.strptime(start_date, "%Y-%m-%d")

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["transaction_id", "user_id", "transaction_date", "amount", "category"])

        for index in range(num_records):
            category = random.choice(CATEGORIES)
            transaction_id = f"TXN{1000 + index}"
            user_id = random.randint(min_user_id, max_user_id)
            transaction_date = (
                start_datetime + timedelta(days=random.randint(0, num_days))
            ).strftime("%Y-%m-%d")
            amount = round(random.uniform(category.min_amount, category.max_amount), 2)

            writer.writerow(
                [transaction_id, user_id, transaction_date, amount, category.name]
            )

    return output_path


if __name__ == "__main__":
    file_path = generate_bank_transactions()
    print(f"Created file: {file_path}")