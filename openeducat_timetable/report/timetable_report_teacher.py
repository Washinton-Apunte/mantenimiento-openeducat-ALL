###############################################################################
#
#    OpenEduCat Inc
#    Copyright (C) 2009-TODAY OpenEduCat Inc(<https://www.openeducat.org>).
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Lesser General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Lesser General Public License for more details.
#
#    You should have received a copy of the GNU Lesser General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
###############################################################################

from odoo import api, models


class ReportTimeTableTeacherGenerate(models.AbstractModel):
    _name = "report.openeducat_timetable.report_timetable_teacher_generate"
    _inherit = "openeducat.timetable.report.mixin"
    _description = "Timetable Teacher Report"

    _session_ids_key = 'teacher_time_table_ids'

    def get_full_name(self, data):
        faculty_name = self.env['op.faculty'].browse(data['faculty_id'][0])
        return faculty_name.name

    def _prepare_session_data(self, session):
        values = super()._prepare_session_data(session)
        values.update({
            'end_datetime': self._format_local(session.end_datetime),
            'course': session.course_id.name,
            'batch': session.batch_id.name,
        })
        return values

    def _prepare_period(self, data):
        period = super()._prepare_period(data)
        period['peropd_time'] = ' To '.join([data['start_datetime'],
                                             data['end_datetime']])
        return period

    @api.model
    def _get_report_values(self, docids, data=None):
        values = super()._get_report_values(docids, data=data)
        values['get_full_name'] = self.get_full_name
        return values
