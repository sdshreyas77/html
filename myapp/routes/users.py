from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.exceptions import NotFound

from models.user import User
from mongoengine.errors import ValidationError, DoesNotExist
from forms.user_form import UserForm


users_bp = Blueprint("users", __name__, template_folder="../templates")


def _get_user_or_404(user_id: str) -> User:
    try:
        return User.objects.get(id=user_id)
    except (ValidationError, DoesNotExist):
        raise NotFound()


@users_bp.get("/")
def list():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)

    # Simple pagination for MongoEngine
    total = User.objects.count()
    items = User.objects.skip((page - 1) * per_page).limit(per_page)

    class Pagination:
        def __init__(self, items, page, per_page, total):
            self.items = list(items)
            self.page = page
            self.per_page = per_page
            self.total = total

        @property
        def pages(self):
            return (self.total + self.per_page - 1) // self.per_page

        @property
        def has_prev(self):
            return self.page > 1

        @property
        def has_next(self):
            return self.page < self.pages

        @property
        def prev_num(self):
            return max(1, self.page - 1)

        @property
        def next_num(self):
            return min(self.pages, self.page + 1)

    users = Pagination(items, page, per_page, total)
    return render_template("users/list.html", users=users)


@users_bp.route("/create", methods=["GET", "POST"])
def create():
    form = UserForm()
    if form.validate_on_submit():
        if User.objects(email=form.email.data).first():
            flash("Email already exists", "warning")
            return render_template("users/create.html", form=form)

        user = User(
            name=form.name.data,
            email=form.email.data,
            phone_number=form.phone_number.data,
        )
        user.save()
        flash("User created", "success")
        return redirect(url_for("users.detail", user_id=str(user.id)))
    return render_template("users/create.html", form=form)


@users_bp.get("/<user_id>")
def detail(user_id: str):
    user = _get_user_or_404(user_id)
    return render_template("users/detail.html", user=user)


@users_bp.route("/<user_id>/edit", methods=["GET", "POST"])
def edit(user_id: str):
    user = _get_user_or_404(user_id)

    form = UserForm(obj=user)
    if form.validate_on_submit():
        # Email uniqueness check
        existing = User.objects(email=form.email.data, id__ne=user.id).first()
        if existing:
            flash("Another user with this email exists", "warning")
            return render_template("users/edit.html", form=form, user=user)

        user.name = form.name.data
        user.email = form.email.data
        user.phone_number = form.phone_number.data
        user.save()
        flash("User updated", "success")
        return redirect(url_for("users.detail", user_id=str(user.id)))

    return render_template("users/edit.html", form=form, user=user)


@users_bp.post("/<user_id>/delete")
def delete(user_id: str):
    user = _get_user_or_404(user_id)
    user.delete()
    flash("User deleted", "success")
    return redirect(url_for("users.list"))


