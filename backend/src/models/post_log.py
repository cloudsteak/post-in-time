"""Post log model for tracking post actions and history."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship

from ..core.database import Base


class PostLog(Base):
    """Post log model for tracking all actions on scheduled posts."""

    __tablename__ = "post_logs"

    id = Column(Integer, primary_key=True, index=True)
    scheduled_post_id = Column(Integer, ForeignKey("scheduled_posts.id", ondelete="CASCADE"), nullable=False)
    action = Column(String(100), nullable=False)  # e.g., 'uploaded', 'scheduled', 'published', 'failed'
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    post = relationship("ScheduledPost", back_populates="logs")

    def __repr__(self) -> str:
        return f"<PostLog {self.id} - {self.action}>"
