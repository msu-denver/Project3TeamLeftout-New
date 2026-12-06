from flask import Blueprint, render_template, redirect, request, url_for, flash
from flask_login import current_user, login_required

from .extensions import db
from .forms import CommentForm
from .models import Comment, Post

bp = Blueprint("campusboard", __name__, url_prefix="/campusboard")

@bp.route("/post/<int:post_id>")
def view_post(post_id):
    post = db.get_or_404(Post, post_id)  # missing posts
    return render_template(
        "view_post.html", 
        post=post, 
        form = CommentForm(), 
        comments=post.comments,
        )

@bp.route("/post/<int:post_id>/comment", methods=["GET", "POST"])
@login_required
def comment(post_id):
    """Create a comment on a post."""
    post = db.get_or_404(Post, post_id)  # Ensure the post exists

    if request.method == "GET":
        return redirect(url_for("campusboard.view_post", post_id=post.id))

    form=CommentForm()
    if form.validate_on_submit():
        new_comment = Comment(
            content=form.content.data,
            user_id=current_user.id, 
            post_id=post.id,
            )
        db.session.add(new_comment)
        db.session.commit()
        flash("Comment added successfully.", "success")
    else:
        for errors in form.errors.values():
            for error in errors:
                flash(error, "error")

    return redirect(
        url_for("campusboard.view_post", post_id=post.id), code=303
        )
