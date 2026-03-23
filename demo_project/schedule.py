def streak_bonus(run_length: int) -> int:
    if run_length <= 0:
        return 0
    if run_length <= 2:
        return 1
    if run_length <= 5:
        return 3
    return 6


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
        bonus = streak_bonus(len(self.tasks))
        return {
            "status": status,
            "days": len(self.tasks),
            "blocks": total_blocks,
            "streak_bonus": bonus,
        }

    def heaviest_day_index(self) -> int:
        if len(self.tasks) == 0:
            return -1
        best_i = 0
        i = 1
        while i < len(self.tasks):
            if self.tasks[i] > self.tasks[best_i]:
                best_i = i
            i += 1
        return best_i


class WeekDigest:
    def __init__(self, tasks: list[int]):
        self.tasks = tasks

    def peak_load(self) -> int:
        if len(self.tasks) == 0:
            return 0
        best = self.tasks[0]
        i = 1
        while i < len(self.tasks):
            if self.tasks[i] > best:
                best = self.tasks[i]
            i += 1
        return best

    def load_band(self) -> str:
        peak = self.peak_load()
        if peak == 0:
            return "empty"
        if peak <= 2:
            return "light"
        if peak <= 5:
            return "medium"
        return "heavy"

    def slack_score(self, target: int) -> int:
        total = 0
        for t in self.tasks:
            total += t
        if total < target:
            return target - total
        if total == target:
            return 0
        return -(total - target)


def weekly_summary(tasks: list[int]) -> dict[str, int | str]:
    planner = WeekPlanner(tasks)
    return planner.weekly_summary()
