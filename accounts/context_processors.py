"""O'qituvchi paneli ramkasi uchun umumiy ma'lumotlar."""


def panel(request):
    """Yon menyudagi «tasdiq kutayotgan o'quvchilar» belgisi.

    Qiymat funksiya: shablon uni faqat ishlatganda chaqiradi (o'quvchi sahifalarida so'rov bo'lmaydi),
    natija so'rov davomida bir marta hisoblanadi.
    """
    user = getattr(request, "user", None)
    if not (user and user.is_authenticated):
        return {}
    cache = {}

    def pending():
        if "n" not in cache:
            from students.models import Student

            cache["n"] = Student.objects.filter(status=Student.Status.PENDING).count()
        return cache["n"]

    return {"panel_pending": pending}
