from logging_setup import setup_logger
import mysql.connector
from contextlib import contextmanager
from config import DB_CONFIG

logger = setup_logger('db_helper')

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(**DB_CONFIG)

    if connection.is_connected():
        print(f'Connection is successful')
    else:
        print(f'Failed in connecting to database')

    cursor = connection.cursor(dictionary=True)

    try:
        yield cursor
        if commit:
            connection.commit()
    finally:
        cursor.close()
        connection.close()


def fetch_all_records():
    logger.info(f'fetch_all_records called')
    with get_db_cursor() as cursor:
        cursor.execute('Select * From Expenses')
        expenses = cursor.fetchall()
        return expenses

def fetch_expenses_for_date(expense_date):
    logger.info(f'fetch_expenses_for_date called with {expense_date}')
    with get_db_cursor() as cursor:
        cursor.execute('Select * From Expenses WHERE expense_date = %s', (expense_date,))
        expenses = cursor.fetchall()
        return expenses

def insert_expense(expense_date, amount, category, notes):
    logger.info(f'insert_expense called with date:{expense_date}, amount:{amount}, category:{category}, notes:{notes}')
    with get_db_cursor(commit=True) as cursor:
        cursor.execute('INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)',
    (expense_date, amount, category, notes,)
        )

def delete_expense(expense_date):
    logger.info(f'delete_expense called with {expense_date}')
    with get_db_cursor(commit=True) as cursor:
        cursor.execute('DELETE FROM expenses WHERE expense_date = %s', (expense_date,))

def fetch_expense_summary_category(start_date, end_date):
    logger.info(f'fetch_expense_summary_category called with start:{start_date} and end:{end_date}')
    with get_db_cursor() as cursor:
        cursor.execute(
            '''Select category, SUM(amount) as total
               From Expenses WHERE expense_date 
               BETWEEN %s and %s
               GROUP BY category; ''' ,
            (start_date, end_date,))
        data = cursor.fetchall()
        return data

def fetch_expense_summary_months():
    logger.info(f'fetch_expense_summary_months called')
    with get_db_cursor() as cursor:
        cursor.execute(
                        '''SELECT month(expense_date) as expense_month, 
                           monthname(expense_date) as month_name,
                           sum(amount) as total FROM expenses
                           GROUP BY expense_month, month_name;''' ,)
        months = cursor.fetchall()
        return months

if __name__ == '__main__':
    #fetch_all_records()
    #expenses = fetch_expenses_for_date('2024-08-15')
    #print(expenses)
    #insert_expense('2024-08-25', 40, 'Food', 'Eat tasty samosa chaat')
    #fetch_expense_summary_category('2024-08-01', '2024-08-05')
    fetch_expense_summary_months()