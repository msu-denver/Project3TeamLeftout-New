# Description: Domain models shared by CampusBoard features.
# Author: Team Left Out (US1)

from flask_login import UserMixin
from sqlalchemy import func
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db, login_manager

class User(UserMixin, db.Model):
    """A registered student or verified teacher."""

    __tablename__ = "users"
    __table_args__ = (
        db.UniqueConstraint("email", name="uq_users_email"),
        db.CheckConstraint(
            "role IN ('student', 'teacher')", name="ck_users_role"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(254), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(7), nullable=False, default="student")
    created_at = db.Column(
        db.DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    def set_password(self, password):
        """Store only a salted password hash."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verify a password against its hash; used by US2 later."""
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    """Allow Flask-Login to reload a user from a future US2 session."""
    try:
        identifier = int(user_id)
    except (TypeError, ValueError):
        return None
    if not 1 <= identifier <= 2147483647:
        return None
    return db.session.get(User, identifier)

class Comment(db.Model):
    """A comment on a post."""

    __tablename__ = "comments"
    __table_args__ = (
        db.CheckConstraint("length(trim(content)) > 0", name="ck_comments_content_not_empty"),
    )

    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False, index=True)
    created_at = db.Column(
        db.DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    user = db.relationship("User", backref=db.backref("comments", lazy=True))
    post = db.relationship("Post", backref=db.backref(
        "comments", 
        lazy=True,
        order_by="Comment.created_at.asc()",
        cascade="all, delete-orphan",
        ),
    )
