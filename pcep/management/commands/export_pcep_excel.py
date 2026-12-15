"""Bazadagi PCEP savollarini Excel'ga (import bilan bir xil ustunlarda) yozadi.

    python manage.py export_pcep_excel chiqish.xlsx
    python manage.py export_pcep_excel chiqish.xlsx --bank module --module 2 --type code_gap
    python manage.py export_pcep_excel shablon.xlsx --template      # bo'sh shablon (Ko'rsatma + namunalar), bazadan o'qimaydi
"""
from django.core.management.base import BaseCommand, CommandError

from pcep.excel_io import questions_workbook, template_workbook
from pcep.export import export_fields, filter_questions
from pcep.modules import module_numbers
from pcep.question_service import BANKS, TYPES


class Command(BaseCommand):
    help = "PCEP savollarini .xlsx ga eksport qiladi (tushuntirishlari bilan)"

    def add_arguments(self, parser):
        parser.add_argument("output", help="chiqish fayli (.xlsx)")
        parser.add_argument("--bank", choices=BANKS)
        parser.add_argument("--module", type=int, help="modul raqami (1–4 yoki qo'shimcha modul)")
        parser.add_argument("--type", choices=TYPES, dest="qtype")
        parser.add_argument("--template", action="store_true", help="savollar o'rniga o'qituvchi shablonini yozadi")

    def handle(self, *args, **opts):
        if not str(opts["output"]).lower().endswith(".xlsx"):
            raise CommandError("Chiqish fayli .xlsx bilan tugashi kerak")
        if opts["template"]:
            template_workbook(modules=module_numbers()).save(opts["output"])
            self.stdout.write(self.style.SUCCESS(f"Shablon -> {opts['output']}"))
            return
        questions = filter_questions(opts["bank"], opts["module"], opts["qtype"])
        wb = questions_workbook(export_fields(questions), modules=module_numbers())
        wb.save(opts["output"])
        self.stdout.write(self.style.SUCCESS(f"{len(questions)} ta savol -> {opts['output']}"))
