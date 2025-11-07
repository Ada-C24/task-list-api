from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..db import db

class Goal(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(nullable=False)
    tasks: Mapped[list["Task"]] = relationship(back_populates="goal")

    def to_dict(self):
        goal_dict = {
            "id": self.id,
            "title": self.title
        }
        return goal_dict

    @classmethod
    def from_dict(cls, goal_data):
        title = goal_data["title"]
        return cls(title=title)

