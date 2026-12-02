from flask import render_template

from app.blueprints.procedure import bp

FLOW_TEMPLATE_MAP = {
    'pregnancy-birth': 'procedure/flow-pregnancy-birth.html',
    'childcare': 'procedure/flow-childcare.html',
    'education': 'procedure/flow-education.html',
    'marriage-divorce': 'procedure/flow-marriage-divorce.html',
    'moving': 'procedure/flow.html',
    'employment-retirement': 'procedure/flow-employment-retirement.html',
    'elderly-care': 'procedure/flow-elderly-care.html',
    'bereavement': 'procedure/flow-bereavement.html',
    'certificates': 'procedure/flow-certificates.html',
    'consultation-troubles': 'procedure/flow-consultation-troubles.html',
    'other': 'procedure/flow-other.html',
}


@bp.route('/list')
def list_():
    return render_template('procedure/list.html', title='手続き・申請')


@bp.route('/flow')
def flow():
    return render_template('procedure/flow.html', title='手続き申請')


@bp.route('/flow/<flow_key>')
def flow_detail(flow_key):
    template_name = FLOW_TEMPLATE_MAP.get(flow_key)
    if not template_name:
        return render_template('procedure/flow.html', title='手続き申請', flow_key=flow_key)
    return render_template(template_name, title='手続き申請', flow_key=flow_key)
