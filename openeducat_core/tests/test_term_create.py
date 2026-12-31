from psycopg2 import IntegrityError

from odoo.tests import TransactionCase
from odoo.tools import mute_logger


class TestTermCreate(TransactionCase):
    """Guardan el resultado de term_create antes de cambiarla, para comparar
    que despues siga igual."""

    def create_terms(self, structure, start='2027-01-01', end='2027-12-31'):
        year = self.env['op.academic.year'].create({
            'name': 'Prueba %s %s' % (structure, start),
            'start_date': start,
            'end_date': end,
            'term_structure': structure,
        })
        year.term_create()
        terms = self.env['op.academic.term'].search(
            [('academic_year_id', '=', year.id)], order='id')
        return year, [(t.name, str(t.term_start_date), str(t.term_end_date))
                      for t in terms]

    def test_01_two_semesters(self):
        year, terms = self.create_terms('two_sem')
        self.assertEqual(terms, [
            ('Semester 1', '2027-01-01', '2027-07-02'),
            ('Semester 2', '2027-07-03', '2027-12-31'),
        ])
        self.assertTrue(year.create_boolean)

    def test_02_three_trimesters(self):
        year, terms = self.create_terms('three_sem')
        self.assertEqual(terms, [
            ('Semester 1', '2027-01-01', '2027-05-02'),
            ('Semester 2', '2027-05-03', '2027-09-01'),
            ('Semester 3', '2027-09-02', '2027-12-31'),
        ])

    def test_03_four_quarters(self):
        year, terms = self.create_terms('four_Quarter')
        self.assertEqual(terms, [
            ('Semester 1', '2027-01-01', '2027-04-02'),
            ('Semester 2', '2027-04-03', '2027-07-03'),
            ('Semester 3', '2027-07-04', '2027-10-03'),
            ('Semester 4', '2027-10-04', '2027-12-31'),
        ])

    def test_04_leap_year(self):
        year, terms = self.create_terms('two_sem', '2028-01-01', '2028-12-31')
        self.assertEqual(terms, [
            ('Semester 1', '2028-01-01', '2028-07-02'),
            ('Semester 2', '2028-07-03', '2028-12-31'),
        ])
        year, terms = self.create_terms('three_sem', '2028-01-01', '2028-12-31')
        self.assertEqual(terms, [
            ('Semester 1', '2028-01-01', '2028-05-02'),
            ('Semester 2', '2028-05-03', '2028-09-02'),
            ('Semester 3', '2028-09-03', '2028-12-31'),
        ])
        year, terms = self.create_terms('four_Quarter', '2028-01-01', '2028-12-31')
        self.assertEqual(terms, [
            ('Semester 1', '2028-01-01', '2028-04-01'),
            ('Semester 2', '2028-04-02', '2028-07-02'),
            ('Semester 3', '2028-07-03', '2028-10-02'),
            ('Semester 4', '2028-10-03', '2028-12-31'),
        ])

    def test_05_others_creates_nothing(self):
        year, terms = self.create_terms('others')
        self.assertEqual(terms, [])
        self.assertTrue(year.create_boolean)

    def test_06_second_call_does_not_duplicate(self):
        year, terms = self.create_terms('two_sem')
        year.term_create()
        self.assertEqual(len(year.academic_term_ids), 2)

    def test_07_structures_with_quarters_fail(self):
        """Ya fallan en la version original: el quarter empieza el mismo dia
        que su semestre y el modelo no permite repetir la fecha de inicio."""
        for structure in ('two_sem_qua', 'two_sem_final', 'final_year'):
            with self.assertRaises(IntegrityError), mute_logger('odoo.sql_db'):
                self.create_terms(structure)
