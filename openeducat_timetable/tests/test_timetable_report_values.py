from odoo.tests import tagged

from .common import SessionFixtureCase

STUDENT = 'report.openeducat_timetable.report_timetable_student_generate'
TEACHER = 'report.openeducat_timetable.report_timetable_teacher_generate'


@tagged('post_install', '-at_install', 'timetable_report')
class TestTimetableReportValues(SessionFixtureCase):

    def setUp(self):
        super().setUp()
        self.late = self._make_session(
            self._dt(2026, 7, 20, 14), self._dt(2026, 7, 20, 15))
        self.early = self._make_session(
            self._dt(2026, 7, 21, 8), self._dt(2026, 7, 21, 9))
        self.ids_ = [self.late.id, self.early.id]

    def _report(self, name):
        return self.env[name].with_context(tz='America/Guayaquil')

    def test_student_report(self):
        result = self._report(STUDENT).get_object(
            {'time_table_ids': self.ids_})
        self.assertEqual(
            [p['line'] for p in result][0]['0']['start_datetime'],
            '2026-07-20 09:00:00')
        self.assertEqual(len(result), 2)
        self.assertNotIn('peropd_time', result[0])
        self.assertEqual(
            set(result[0]['line']['0']),
            {'period', 'start_datetime', 'day', 'subject'})

    def test_teacher_report(self):
        result = self._report(TEACHER).get_object(
            {'teacher_time_table_ids': self.ids_})
        self.assertEqual(
            result[0]['peropd_time'],
            '2026-07-20 09:00:00 To 2026-07-20 10:00:00')
        self.assertEqual(result[1]['line']['1']['batch'], self.batch.name)
        self.assertEqual(result[1]['line']['1']['course'], self.course.name)

    def test_heading(self):
        for name in (STUDENT, TEACHER):
            self.assertEqual(len(self.env[name].get_heading()), 7)
