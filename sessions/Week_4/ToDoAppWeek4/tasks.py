# Import the datetime module to work with dates and times
import datetime

class Task:
    """Represents a task in a to-do list."""

    def __init__(self, title: str, due_date: datetime.datetime, description: str = "") -> None:
        """
        Creates a new task with a title, due date

        Args:
            title (str): What the task is about.
            due_date (datetime): When the task should be finished.
            description (str): A short explanation about the task (optional).

        """
        self.title = title  # the name or title of the task
        self.completed = False  # task is not done yet
        self.date_created = datetime.datetime.now()  # time the task was created
        self.due_date = due_date  # when the task is due
        self.date_completed = datetime.datetime(1900, 1, 1)  # default value meaning "not yet completed"
        self.description = description  # optional description of the task

    def __str__(self) -> str:
        """
        Returns a readable summary of the task.
        Shows if the task is completed, when it was created and due, and its description.
        """
        status = "Yes" if self.completed else "No"  # show 'Yes' if completed
        # Show completed date only if task has been marked as done
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Description: {self.description} | "
            f"Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} "
        )

    def mark_completed(self) -> None:
        """
        Marks the task as completed.

        This also saves the exact date and time the task was marked as done.
        """
        self.completed = True
        self.date_completed = datetime.datetime.now()  # set the time it was completed
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        """
        Updates the task's title.

        Args:
            new_title (str): The new title the user wants to use.
        """
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

    def change_description(self, new_description: str) -> None:
        """
        Updates the task's description.

        Args:
            new_description (str): The new description the user wants to use.
        """
        old = self.description
        self.description = new_description
        print(f"Changed description from '{old}' to '{new_description}'.")
