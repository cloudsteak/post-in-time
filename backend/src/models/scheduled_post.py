"""Scheduled post model for video upload and scheduling management."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum

from ..core.database import Base


class PostStatus(str, enum.Enum):
    """Post status enumeration."""
    PENDING = "pending"
    PROCESSING = "processing"
    SCHEDULED = "scheduled"
    PUBLISHING = "publishing"
    PUBLISHED = "published"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ScheduledPost(Base):
    """Scheduled post model for managing video posts."""

    __tablename__ = "scheduled_posts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    social_account_id = Column(Integer, ForeignKey("social_accounts.id", ondelete="CASCADE"), nullable=False)

    # Video information
    video_s3_key = Column(String(500), nullable=True)
    video_filename = Column(String(255), nullable=False)
    video_size_mb = Column(Integer, nullable=True)

    # Post content
    title = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    hashtags = Column(Text, nullable=True)  # Comma-separated or JSON
    first_comment = Column(Text, nullable=True)

    # Scheduling
    scheduled_time = Column(DateTime, nullable=False)
    published_at = Column(DateTime, nullable=True)

    # Status
    status = Column(SQLEnum(PostStatus), default=PostStatus.PENDING, nullable=False)
    platform_post_id = Column(String(255), nullable=True)
    error_message = Column(Text, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="scheduled_posts")
    social_account = relationship("SocialAccount", back_populates="scheduled_posts")
    logs = relationship("PostLog", back_populates="post", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<ScheduledPost {self.id} - {self.status}>"
