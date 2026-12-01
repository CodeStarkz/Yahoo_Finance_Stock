from datetime import timedelta
from pendulum import datetime
from airflow.sdk import dag, task

default_args = {
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


@dag(
    dag_id="Job_Hunter_mailer_noon",
    schedule="0 14 * * 1-5",  # Monday–Friday at 14:00 PM IST
    default_args=default_args,
    start_date=datetime(2026, 1, 1, tz="Asia/Kolkata"),
    catchup=False,
    is_paused_upon_creation=False,
)
def Job_Hunter_mailer_noon():
    @task.bash(task_id="changing_path_to_Job_Hunter_directory")
    def changing_path_to_Job_Hunter_directory():
        return  "cd /Users/abhisheksingh/Job_Hunter"

    @task.bash(task_id="activating_its_virtual_environment")
    def activate_venv():
        return 'source /Users/abhisheksingh/Job_Hunter/.venv/bin/activate'

    @task.bash(task_id="running_python_application")
    def python_application():
        return (
            "export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES && "
            "cd /Users/abhisheksingh/Job_Hunter && "
            "/Users/abhisheksingh/Job_Hunter/.venv/bin/python main.py"
        )

    @task.bash(task_id="deactivating_its_virtual_environment")
    def deactivate_venv():
        return "echo 'Finished running main.py'"

    # initializing the tasks
    t1 = changing_path_to_Job_Hunter_directory()
    t2 = activate_venv()
    t3 = python_application()
    t4 = deactivate_venv()

    # setting order of execution
    t1 >> t2 >> t3 >> t4


Job_Hunter_mailer_noon()
