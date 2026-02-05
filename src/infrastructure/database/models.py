from sqlalchemy import Table, Column, String, Boolean, DateTime, ForeignKey, MetaData
from sqlalchemy.dialects.postgresql import UUID


metadata = MetaData()

trees_table = Table(
    "trees",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("created_at", DateTime, nullable=False)
)

apples_table = Table(
    "apples",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("tree_id", UUID(as_uuid=True), ForeignKey("trees.id"), nullable=False),
    Column("color", String(10), nullable=False),
    Column("is_picked", Boolean, nullable=False, default=False),
    Column("created_at", DateTime, nullable=False)
)
