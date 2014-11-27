import logging

from flask import Blueprint, redirect, render_template, url_for
from bson.objectid import ObjectId

from hope.storage import storage
from hope.domain.method import (calc_percentage_identity,
                                calc_required_modeling_percentage)
from hope.domain.models import get_aa_for_letter
from hope.domain.report import create_report
from hope.frontend.dashboard.forms import InputForm


_log = logging.getLogger(__name__)

bp = Blueprint('report', __name__, static_folder='/tmp/hope')


@bp.route("/input", methods=['GET', 'POST'])
def input():
    form = InputForm()
    if form.validate_on_submit():
        report_id = create_report(form.sequence.data,
                                  form.position.data,
                                  form.mutation.data)
        return redirect(url_for('report.progress', report_id=report_id))
    return render_template("report/input.html", form=form)


@bp.route("/progress/<report_id>", methods=['GET'])
def progress(report_id):
    return render_template("report/progress.html", report_id=report_id)


@bp.route("/report/<report_id>", methods=['GET'])
def report(report_id):
    # TODO: Why not pass the report object and use jinja filters to access the
    #       cool stuff? Would that be insane?

    # TODO: Get user sequence in order to get the wildtype.
    # TODO: Tidy this up. Factor out perhaps.

    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    _log.info(report['best_blast_pdb'])

    for sequence_id in report['sequences']:
        sequence = storage.find_one('sequences', {'_id': sequence_id})
        if sequence['source'] == 'user':
            break
    else:
        assert False

    pct_identity = calc_percentage_identity(report['best_blast_pdb'])
    required_pct_identity = calc_required_modeling_percentage(
        report['best_blast_pdb'])

    method_data = {
        'best_blast_pdb': report['best_blast_pdb'],
        'best_blast_su': report['best_blast_su'],
        'pdb_pct_identity': pct_identity,
        'pdb_required_pct_identity': required_pct_identity
    }

    wildtype = get_aa_for_letter(sequence['residues'][report['position']])
    mutant = get_aa_for_letter(report['mutant'])
    position = report['position']

    images = {still.rsplit('_')[-1]: still for still in report['stills']}
    movies = {movie.rsplit('_')[-1]: movie for movie in report['movies']}

    # TODO: Some features with start != end are not ranges. Handle these.
    features = []
    adjacent_features = []
    for feature_id in sequence['features']:
        feature = storage.find_one('features', {'_id': feature_id})

        # TODO: This shouldn't be needed.
        start = feature['start']
        end = feature['end']
        if start > end:
            tmp = start
            start = end
            end = tmp

        # TODO: Should adjacent features include the features at the given
        #       position if they overlap?
        if position >= start and position <= end:
            features.append(feature)

        if position >= start - 1 and position <= end + 1:
            adjacent_features.append(feature)

    return render_template("report/output.html", report_id=report_id,
                           method_data=method_data,
                           wildtype=wildtype, mutant=mutant, position=position,
                           features=features,
                           adjacent_features=adjacent_features,
                           images=images, movies=movies)
