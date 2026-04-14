from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from job_hive import Job


class Pipeline:
    """
    Represents a pipeline of jobs in the job hive.
    Tasks will be executed in the order they are passed, with the result of each task being passed as the first argument to the next task.
    """

    def __init__(self, *args: 'Job') -> None:
        self._jobs = list(args)
        self._locked = False

    def add_task(self, job: 'Job'):
        """
        Adds a job to the pipeline.
        """
        self._jobs.append(job)

    @property
    def jobs(self):
        return self._jobs

    @property
    def lock(self):
        return self._locked

    def __enter__(self):
        if self._locked:
            raise RuntimeError("Pipeline cannot reuse commit")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            raise RuntimeError("Pipeline commit failed") from exc_val
        self._locked = True

    def __len__(self):
        return len(self._jobs)

    def __repr__(self):
        return f"Pipeline(jobs={self._jobs})"
