def classify_day_load(tasks: list[int]) -> str:
    planner = WeekPlanner(tasks)
    return planner.classify_load()


def plan_focus_blocks(tasks: list[int]) -> list[int]:
    planner = WeekPlanner(tasks)
    return planner.focus_blocks()


class WeekPlanner:
    def __init__(self, tasks: list[int]):
        self.tasks = tasks

    def classify_load(self) -> str:
        total = 0
        heavy_days = 0
        light_days = 0

        for task_count in self.tasks:
            total += task_count
            if task_count >= 6:
                heavy_days += 1
            elif task_count <= 2:
                light_days += 1

        if len(self.tasks) == 0:
            return "no-data"
        if total >= 30 or heavy_days >= 3:
            return "overloaded"
        if light_days >= len(self.tasks) - 1:
            return "underloaded"
        return "balanced"

    def focus_blocks(self) -> list[int]:
        blocks = []
        index = 0

        while index < len(self.tasks):
            task_count = self.tasks[index]
            if task_count >= 6:
                blocks.append(3)
            elif task_count >= 3:
                blocks.append(2)
            else:
                blocks.append(1)
            index += 1

        return blocks

    def weekly_summary(self) -> dict[str, int | str]:
        blocks = self.focus_blocks()

        total_blocks = 0
        for block in blocks:
            total_blocks += block

        status = self.classify_load()
        return {"status": status, "days": len(self.tasks), "blocks": total_blocks}


def weekly_summary(tasks: list[int]) -> dict[str, int | str]:
    planner = WeekPlanner(tasks)
    return planner.weekly_summary()
