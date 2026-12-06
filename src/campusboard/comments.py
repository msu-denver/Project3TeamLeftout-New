from flask import (
    Blueprint,
    abort,
    render_template,
    redirect,
    request,
    url_for,
    flash,
)
from flask_login import current_user, login_required
from sqlalchemy.exc import SQLAlchemyError

from .repositories.posts import get_post
from .services.comments import create_comment

bp = Blueprint("comments", __name__)


@bp.post("/posts/<int:post_id>/comment")
@login_required
def comment(post_id):
    """Create a comment on a post."""
    post = get_post(post_id)
    if post is None:
        abort(404, description="Post not found")
    try:
        comment, errors = create_comment(
            current_user.get_current_object(),
            post,
            request.form.get("content", "")
        )
    except SQLAlchemyError:
        flash("Couldn't save comment. Please try again.", "error")
        return render_template("post_detail.html", post=post, errors={}), 503
    if errors:
        return render_template(
            "post_detail.html", post=post, errors=errors
            ), 400
    flash("Comment has been added", "success")
    detail_url = url_for("posts.post_detail", post_id=post.id)
    return redirect(detail_url, + "#replies", code=303)
