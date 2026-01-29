# dags/walmart_etl_dag.py

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd

def load_csv_to_staging(table_name, file_path):
    import snowflake.connector

    conn = snowflake.connector.connect(
        user='PRAGATI23',
        password='ujJCDKtRBPh6GuN',
        account='UCPATOK-SF55146',
        warehouse='COMPUTE_WH',
        database='WALMART',
        schema='staging'
    )
    cs = conn.cursor()
    df = pd.read_csv(file_path)
    cs.execute(f"TRUNCATE TABLE {table_name}")
    for _, row in df.iterrows():
        columns = ', '.join(df.columns)
        values = ', '.join([f"'{str(x).replace(\"'\", \"''\")}'" for x in row.tolist()])
        cs.execute(f"INSERT INTO {table_name} ({columns}) VALUES ({values})")
    cs.close()
    conn.close()

def transform_load_to_warehouse():
    import snowflake.connector

    conn = snowflake.connector.connect(
        user='PRAGATI23',
        password='ujJCDKtRBPh6GuN',
        account='UCPATOK-SF55146',
        warehouse='COMPUTE_WH',
        database='WALMART'
    )
    cs = conn.cursor()
    queries = [
        "INSERT INTO warehouse.Dim_Product SELECT * FROM staging.Dim_Product",
        "INSERT INTO warehouse.Fact_Sales SELECT * FROM staging.Fact_Sales",
        "INSERT INTO warehouse.Dim_Store SELECT * FROM staging.Dim_Store",
        "INSERT INTO warehouse.Dim_Customer SELECT * FROM staging.Dim_Customer",
        "INSERT INTO warehouse.Dim_Supplier SELECT * FROM staging.Dim_Supplier",
        "INSERT INTO warehouse.Dim_Date SELECT * FROM staging.Dim_Date",
        "INSERT INTO warehouse.Fact_Inventory SELECT * FROM staging.Fact_Inventory",
        "INSERT INTO warehouse.Fact_Returns SELECT * FROM staging.Fact_Returns",
        "INSERT INTO warehouse.Dim_Return_Reason SELECT * FROM staging.Dim_Return_Reason"
    ]
    for q in queries:
        cs.execute(q)
    cs.close()
    conn.close()

default_args = {'owner': 'airflow', 'start_date': datetime(2024, 1, 1), 'retries': 1}

with DAG('walmart_etl_dag', default_args=default_args, schedule_interval=None, catchup=False) as dag:
    tasks = []
    files = [
        ('Dim_Product', '/opt/airflow/dags/Dim_Product.csv'),
        ('Fact_Sales', '/opt/airflow/dags/Fact_Sales.csv'),
        ('Dim_Store', '/opt/airflow/dags/Dim_Store.csv'),
        ('Dim_Customer', '/opt/airflow/dags/Dim_Customer.csv'),
        ('Dim_Supplier', '/opt/airflow/dags/Dim_Supplier.csv'),
        ('Dim_Date', '/opt/airflow/dags/Dim_Date.csv'),
        ('Fact_Inventory', '/opt/airflow/dags/Fact_Inventory.csv'),
        ('Fact_Returns', '/opt/airflow/dags/Fact_Returns.csv'),
        ('Dim_Return_Reason', '/opt/airflow/dags/Dim_Return_Reason.csv')
    ]
    for table, path in files:
        task = PythonOperator(
            task_id=f'load_{table.lower()}',
            python_callable=load_csv_to_staging,
            op_kwargs={'table_name': table, 'file_path': path}
        )
        tasks.append(task)
    transform = PythonOperator(
        task_id='transform_load_to_warehouse',
        python_callable=transform_load_to_warehouse
    )
    tasks >> transform
