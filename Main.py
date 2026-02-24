from scheduler import WeatherScheduler
from tasks import collect_weather_task   
from config import TIME

def main():
    scheduler = WeatherScheduler()

    # 每天固定时间执行
    scheduler.add_daily_job(
        collect_weather_task,
        TIME,
        job_name="morning_weather"
    )


    # scheduler2=WeatherScheduler()

    # scheduler2.add_interval_job(
    #     collect_weather_task,
    #     1,
    #     job_name="morning_weather"
    # )

    


    scheduler.run_job_immediately("morning_weather")

    scheduler.start(background=False)

if __name__ == "__main__":
    main()