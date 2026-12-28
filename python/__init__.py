# [INPUT]: 同包 client 的任务接口
# [OUTPUT]: create_task 与 wait_for_task
# [POS]: beatapi-kling-4-5 的 Python 包入口
# [PROTOCOL]: 变更时更新此头部，然后检查 AGENTS.md
from .client import create_task, wait_for_task

__all__ = ["create_task", "wait_for_task"]
