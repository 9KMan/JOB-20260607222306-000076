"""Airflow DAG for the Looker ETL pipeline."""

from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

try:
    from src.workers.webhook_processor import WebhookProcessor
except ImportError:
    WebhookProcessor = None

try:
    from src.services.etl import ETLService
except ImportError:
    ETLService = None

try:
    from src.notification import SlackNotifier
except ImportError:
    SlackNotifier = None


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'retries': 1,
}


with DAG(
    'looker_etl_pipeline',
    default_args=default_args,
    description='Looker ETL pipeline with 12-hour schedule',
    schedule_interval='0 */12 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
) as dag:

    ingest_data = PythonOperator(
        task_id='ingest_data',
        python_callable=lambda: WebhookProcessor().process_pending() if WebhookProcessor else None,
    )

    run_etl = PythonOperator(
        task_id='run_etl',
        python_callable=lambda: ETLService(None).run_etl('processed_data', 'transformed_records') if ETLService else None,
    )

    notify_on_failure = PythonOperator(
        task_id='notify_on_failure',
        python_callable=lambda: SlackNotifier('').send_alert('ETL pipeline failed', 'error') if SlackNotifier else None,
    )

    ingest_data >> run_etl
    run_etl >> notify_on_failure