from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user
from datetime import datetime
from forms.forms import EmptyForm
from services.admin_service import get_config_data, save_config_data

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/config', methods=['GET', 'POST'])
def config():
    if not current_user.is_authenticated:
        return redirect(url_for('auth.login'))

    form = EmptyForm()
    year = request.args.get('anio', datetime.now().year, type=int)

    if form.validate_on_submit():
        year_post = request.form.get('anio', type=int)
        save_config_data(request.form, year_post)
        flash(f'Metas guardadas para {year_post}.', 'success')
        return redirect(url_for('admin.config', anio=year_post))

    data = get_config_data(year)
    return render_template('admin/config.html', form=form, data=data)
