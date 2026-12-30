# Part of OpenEduCat. See LICENSE file for full copyright & licensing details.

##############################################################################
#
#    OpenEduCat Inc
#    Copyright (C) 2009-TODAY OpenEduCat Inc(<https://www.openeducat.org>).
#
##############################################################################

from datetime import timedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class OpAcademicYear(models.Model):
    _name = 'op.academic.year'
    _description = "Academic Year"

    name = fields.Char('Name', required=True)
    start_date = fields.Date('Start Date', required=True)
    end_date = fields.Date('End Date', required=True)

    term_structure = fields.Selection([('two_sem', 'Two Semesters'),
                                       ('two_sem_qua', 'Two Semesters '
                                                       'subdivided by Quarters'),
                                       ('two_sem_final', 'Two Semesters subdivided'
                                                         ' by Quarters and '
                                                         'Final Exams'),
                                       ('three_sem', 'Three Trimesters'),
                                       ('four_Quarter', 'Four Quarters'),
                                       ('final_year', 'Final Year Grades'
                                                      ' subdivided by Quarters'),
                                       ('others', 'Other(overlapping terms,'
                                                  ' custom schedules)')],
                                      string='Term Structure', default='two_sem',
                                      required=True)
    academic_term_ids = fields.One2many('op.academic.term', 'academic_year_id',
                                        string='Academic Terms')
    create_boolean = fields.Boolean()
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.user.company_id)

    _unique_name = models.Constraint('UNIQUE(name)', 'Name must be unique.')

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for record in self:
            if record.start_date and record.end_date and record.start_date > record.end_date:
                raise ValidationError(_("End Date cannot be set before Start Date."))

    def _get_terms(self, name, from_d, to_d, parts, num=0):
        """Divide the dates in equal parts and return the data of each term."""
        day = ((to_d - from_d).days + 1) / parts
        res = []
        for i in range(1, parts):
            res.append({'name': name + ' ' + str(num + i),
                        'from_date': from_d,
                        'to_date': (from_d + timedelta(days=day))})
            from_d = from_d + timedelta(days=day + 1)
        res.append({'name': name + ' ' + str(num + parts),
                    'from_date': from_d,
                    'to_date': to_d})
        return res

    def _create_terms(self, terms, parent_term=False):
        """Create the academic terms of this year."""
        for term in terms:
            self.env['op.academic.term'].create({
                'name': term['name'],
                'term_start_date': term['from_date'],
                'term_end_date': term['to_date'],
                'academic_year_id': self.id,
                'parent_term': parent_term,
            })

    def _create_semesters_with_quarters(self, final_exam=False):
        """Create two semesters and divide each one in two quarters."""
        num = 0
        final = 1
        for term in self._get_terms('Semester', self.start_date, self.end_date, 2):
            self._create_terms([term])
            sub_term = self.academic_term_ids[-1]
            sub_from_d = sub_term.term_start_date
            sub_to_d = sub_term.term_end_date
            result = self._get_terms('Quarter', sub_from_d, sub_to_d, 2, num)
            if final_exam:
                result[1]['to_date'] = sub_to_d - timedelta(days=1)
                result.append({'name': 'Final Exam' + ' ' + str(final),
                               'from_date': sub_to_d,
                               'to_date': sub_to_d})
            num = num + 2
            final = final + 1
            self._create_terms(result, sub_term.id)

    def term_create(self):
        self.create_boolean = True
        structure = self.term_structure
        if self.academic_term_ids:
            return
        from_d = self.start_date
        to_d = self.end_date
        if structure == 'two_sem':
            self._create_terms(self._get_terms('Semester', from_d, to_d, 2))
        elif structure == 'two_sem_qua':
            self._create_semesters_with_quarters()
        elif structure == 'two_sem_final':
            self._create_semesters_with_quarters(final_exam=True)
        elif structure == 'three_sem':
            self._create_terms(self._get_terms('Semester', from_d, to_d, 3))
        elif structure == 'four_Quarter':
            self._create_terms(self._get_terms('Semester', from_d, to_d, 4))
        elif structure == 'final_year':
            self._create_terms([{'name': 'Semester 1',
                                 'from_date': from_d,
                                 'to_date': to_d}])
            for sub_term in self.academic_term_ids:
                self._create_terms(
                    self._get_terms('Quarter', from_d, to_d, 4), sub_term.id)
                