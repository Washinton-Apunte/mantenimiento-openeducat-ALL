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

import calendar
import time
from datetime import datetime

import pytz
from odoo import _, api, fields, models, tools


class ReportTimetableMixin(models.AbstractModel):
    _name = "openeducat.timetable.report.mixin"
    _description = "Timetable Report Mixin"

    # Clave de `data` con los ids de sesiones; la define cada reporte.
    _session_ids_key = None

    def _convert_to_local_timezone(self, time):
        '''
            Converts time as per local timezone.
        '''
        if time:
            timezone = pytz.timezone(self.env.context.get('tz') or 'UTC')
            utc_in_time = pytz.UTC.localize(fields.Datetime.from_string(time))
            local_time = utc_in_time.astimezone(timezone)
            return local_time

    def _format_local(self, value):
        return self._convert_to_local_timezone(value).strftime(
            tools.DEFAULT_SERVER_DATETIME_FORMAT)

    def _prepare_session_data(self, session):
        oldDate = pytz.UTC.localize(
            fields.Datetime.from_string(session.start_datetime))
        return {
            'period': session.timing,
            'start_datetime': self._format_local(session.start_datetime),
            'day': str(datetime.weekday(oldDate)),
            'subject': session.subject_id.name,
        }

    def _prepare_period(self, data):
        return {
            'name': data['period'],
            'line': {data['day']: data},
        }

    def sort_tt(self, data_list):
        main_list = []
        f = []
        for d in data_list:
            if d['period'] not in f:
                f.append(d['period'])
                main_list.append(self._prepare_period(d))
            else:
                for m in main_list:
                    if m['name'] == d['period']:
                        m['line'][d['day']] = d
        return main_list

    def get_heading(self):
        return [_(calendar.day_name[0]),
                _(calendar.day_name[1]),
                _(calendar.day_name[2]),
                _(calendar.day_name[3]),
                _(calendar.day_name[4]),
                _(calendar.day_name[5]),
                _(calendar.day_name[6])]

    def get_object(self, data):
        sessions = self.env['op.session'].browse(data[self._session_ids_key])
        data_list = [self._prepare_session_data(s) for s in sessions]
        ttdl = sorted(data_list, key=lambda k: k['start_datetime'])
        return self.sort_tt(ttdl)

    @api.model
    def _get_report_values(self, docids, data=None):
        model = self.env.context.get('active_model')
        docs = self.env[model].browse(self.env.context.get('active_id'))
        return {
            'doc_ids': self.ids,
            'doc_model': model,
            'docs': docs,
            'data': data,
            'time': time,
            'get_object': self.get_object,
            'get_heading': self.get_heading,
        }
