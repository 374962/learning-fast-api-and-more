from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column



class Base(DeclarativeBase):
    pass


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str]
    pomodoro_count: Mapped[int]
    categories_id: Mapped[int]



class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str]