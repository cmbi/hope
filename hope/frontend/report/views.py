import logging
import os

from flask import (abort, Blueprint, current_app, redirect, render_template,
                   request, send_from_directory, url_for)
from bson.objectid import ObjectId

from hope.storage import storage
from hope.domain.method import (calc_percentage_identity,
                                calc_required_modeling_percentage)
from hope.domain.models import get_aa_for_letter
from hope.domain.sequence.providers.mrs import MrsSequenceProvider
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.report import create_report, recreate_report, get_status
from hope.frontend.dashboard.forms import InputForm


_log = logging.getLogger(__name__)

bp = Blueprint('report', __name__)


@bp.route("/input", methods=['GET', 'POST'])
def input():
    form = InputForm()
    if form.validate_on_submit():
        report_id = create_report(form.sequence.data, form.position.data,
                                  form.mutation.data)

        return redirect(url_for('report.progress', report_id=report_id))
    return render_template("report/input.html", form=form)


@bp.route("/progress/<report_id>", methods=['GET'])
def progress(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    if report is None:
        raise ValueError("Report not found: {}".format(report_id))

    # If the report failed, try to recreate it.
    statuses = get_status(report)
    status_values = [ts['status'] for ts in statuses]
    if any([s == "FAILURE" for s in status_values]):
        _log.info("Existing report failed. Recreating.")
        recreate_report(report)
    return render_template("report/progress.html", report_id=report_id)


@bp.route("/report/<report_id>", methods=['GET'])
def report(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    if report is None:
        abort(404)

    # If the report failed, redirect to the progress page.
    statuses = get_status(report)
    status_values = [ts['status'] for ts in statuses]
    if any([s == "FAILURE" for s in status_values]):
        _log.info("Report failed, redirecting to progress page.")
        return redirect(url_for('report.progress', report_id=report_id))

    # If the report is still running, redirect to the progress page.
    if any([s == "PENDING" or s == "STARTED" for s in status_values]):
        _log.info("Report still running, redirecting to progress page.")
        return redirect(url_for('report.progress', report_id=report_id))

    sequence = storage.find_one('sequences', {'report_id': ObjectId(report_id),
                                              'source': 'user'})
    assert sequence is not None

    pct_identity = calc_percentage_identity(report['best_blast_pdb'])
    required_pct_identity = calc_required_modeling_percentage(
        report['best_blast_pdb'])

    method_data = {
        'best_blast_pdb': report['best_blast_pdb'],
        'best_blast_su': report['best_blast_su'],
        'pdb_pct_identity': pct_identity,
        'pdb_required_pct_identity': required_pct_identity
    }

    wildtype = get_aa_for_letter(sequence['residues'][report['position']-1])
    mutant = get_aa_for_letter(report['mutant'])
    position = report['position']

    # Collect the image and movie paths. The views need the last folder and
    # filename only.
    images = {still.rsplit('_')[-1]: os.path.join(
        os.path.basename(os.path.dirname(still)),
        os.path.basename(still))
        for still in report['stills']}
    movies = {movie.rsplit('_')[-1]: os.path.join(
        os.path.basename(os.path.dirname(movie)),
        os.path.basename(movie))
        for movie in report['movies']}

    # Get all features affected by this mutation
    fs = storage.find('features', {'sequence_id': sequence['_id']})
    features = []
    adjacent_features = []
    for feature in fs:
        if 'position' in feature:
            if feature['position'] == position:
                features.append(feature)
            if feature['position'] - 1 == position or \
               feature['position'] + 1 == position:
                adjacent_features.append(feature)
        elif 'beg' in feature and 'end' in feature:
            if position >= feature['beg'] and position <= feature['end']:
                features.append(feature)
            if position >= feature['beg'] - 1 and \
               position <= feature['end'] + 1:
                adjacent_features.append(feature)
        elif 'pos_from' in feature and 'pos_to' in feature:
            # Contact feature
            if feature['pos_from'] == position or \
               feature['pos_to'] == position:
                features.append(feature)
            if feature['pos_from'] - 1 == position or \
               feature['pos_from'] + 1 == position or \
               feature['pos_to'] - 1 == position or \
               feature['pos_to'] + 1 == position:
                adjacent_features.append(feature)
        else:
            assert False

    return render_template("report/output.html", report_id=report_id,
                           method_data=method_data,
                           wildtype=wildtype, mutant=mutant, position=position,
                           features=features,
                           adjacent_features=adjacent_features,
                           images=images, movies=movies)


@bp.route('/get_sequence')
def get_sequence():
    pdb_id = request.args.get('pdb_id', None)
    uniprot_id = request.args.get('uniprot_id', None)

    if pdb_id:
        sequence = MrsSequenceProvider.get_sequence(pdb_id)
    elif uniprot_id:
        sequence = UniprotSequenceProvider.get_sequence(uniprot_id)
    return sequence


@bp.route('/yasara/<path:filename>')
def yasara_file(filename):
    return send_from_directory(current_app.config['YASARA_OUTPUT_DIR'],
                               filename)
