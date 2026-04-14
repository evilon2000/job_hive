import time
from job_hive import HiveWork, Job, Pipeline
from job_hive.queue.redis_queue import RedisQueue
from test_functions import add_one, multiply_by_two, subtract_three

def test_pipeline():
    # 创建Redis队列
    queue = RedisQueue('test_pipeline', host='localhost', port=2004)
    # 创建HiveWork实例
    work = HiveWork(queue)
    
    # 创建任务
    job1 = Job(add_one, 5)
    job2 = Job(multiply_by_two)
    job3 = Job(subtract_three)
    
    # 创建pipeline
    pipeline = Pipeline(job1, job2, job3)
    
    # 提交pipeline
    print("Starting pipeline...")
    try:
        result_job = work.pipeline_commit(pipeline)
        
        # 打印结果
        if result_job:
            print(f"Pipeline completed! Final result: {result_job.result}")
            print(f"Job status: {result_job.status}")
            if result_job.error:
                print(f"Job error: {result_job.error}")
        else:
            print("Pipeline failed!")
    except Exception as e:
        print(f"Error during pipeline execution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_pipeline()
