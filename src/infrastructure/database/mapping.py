from sqlalchemy.orm import registry, relationship

from src.domain.entities import Tree, Apple
from src.infrastructure.database.models import trees_table, apples_table


mapper_registry = registry()


def configure_mappers() -> None:
    mapper_registry.map_imperatively(
        Tree,
        trees_table,
        properties={
            "apples": relationship(
                Apple,
                back_populates="tree",
                lazy="selectin",
                cascade="all, delete-orphan"
            )
        }
    )

    mapper_registry.map_imperatively(
        Apple,
        apples_table,
        properties={"tree": relationship(Tree, back_populates="apples", lazy="joined")}
    )
